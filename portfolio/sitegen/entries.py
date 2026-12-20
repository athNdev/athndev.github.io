"""Load Markdown entries and render article content with the design templates."""
from datetime import date
from html.parser import HTMLParser
import re
import tomllib
import unicodedata

from jinja2 import TemplateNotFound
from markdown_it import MarkdownIt
from markdown_it.token import Token
from markupsafe import Markup

from .assets import ASSETS, image_size

MARKDOWN = MarkdownIt("commonmark", {"html": False})
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def render_article_elements(tokens, entry, templates):
    """Replace opt-in fences with trusted, article-local HTML templates."""
    elements = entry.get("elements", {})
    slug = entry["slug"]
    if not isinstance(elements, dict) or any(
        not NAME.fullmatch(name) or not isinstance(fields, dict) or
        any(not isinstance(value, str) or not value.strip() for value in fields.values())
        for name, fields in elements.items()
    ):
        raise ValueError(f"{slug}: elements must be named tables of non-empty text fields")

    placed = set()
    for token in tokens:
        if token.type != "fence" or not token.info.split() or token.info.split()[0] != "article-element":
            continue
        name = token.info.removeprefix("article-element").strip()
        if token.level != 0 or token.content.strip() or not NAME.fullmatch(name):
            raise ValueError(f"{slug}: use an empty top-level article-element fence with one name")
        if name not in elements or name in placed:
            raise ValueError(f"{slug}: declare and place article element {name!r} exactly once")
        template_path = f"articles/{slug}/{name}.html"
        try:
            template = templates.get_template(template_path)
        except TemplateNotFound as error:
            raise ValueError(f"{slug}: missing article template {template_path}") from error
        token.type = "html_block"
        token.content = template.render(fields=elements[name], diagrams=entry.get("diagrams", {}))
        placed.add(name)
    if unused := elements.keys() - placed:
        raise ValueError(f"{slug}: unplaced article elements {', '.join(sorted(unused))}")


class ArticleIds(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {"on-this-page", "related", "theme-toggle"}

    def handle_starttag(self, tag, attrs):
        self.ids.update(value for name, value in attrs if name == "id" and value)


def heading_text(tokens):
    text = []
    for token in tokens:
        if token.type in {"text", "code_inline"}:
            text.append(token.content)
        elif token.type in {"softbreak", "hardbreak"}:
            text.append(" ")
        elif token.type == "image":
            text.append(heading_text(token.children or []))
    return "".join(text)


def article_sections(tokens):
    existing = ArticleIds()
    for token in tokens:
        if token.type == "html_block":
            existing.feed(token.content)
    existing.close()

    sections = []
    for index, heading in enumerate(tokens):
        if heading.type != "heading_open" or heading.tag != "h2" or heading.level != 0:
            continue
        label = " ".join(heading_text(tokens[index + 1].children or []).split())
        if not label:
            continue
        title = unicodedata.normalize("NFC", label.casefold())
        base = re.sub(r"[^\w]+|_+", "-", title).strip("-") or "section"
        anchor, suffix = base, 2
        while anchor in existing.ids:
            anchor = f"{base}-{suffix}"
            suffix += 1
        existing.ids.add(anchor)
        heading.attrSet("id", anchor)
        heading.attrSet("tabindex", "-1")
        sections.append((anchor, label))
    return sections


def render_body(body, entry, templates, asset_directory):
    diagrams = entry.get("diagrams", {})
    wide = entry["collection"] == "projects"
    lead = entry if wide and entry["image"] else None
    environment = {}
    tokens = MARKDOWN.parse(body.strip(), environment)
    figures = templates.get_template("partials/media.html").module
    render_article_elements(tokens, entry, templates)
    entry["sections"] = article_sections(tokens)
    for index, inline in enumerate(tokens[1:-1], 1):
        opening, closing = tokens[index - 1], tokens[index + 1]
        if inline.type != "inline" or opening.type != "paragraph_open" or closing.type != "paragraph_close":
            continue
        if len(inline.children) != 1 or inline.children[0].type != "image":
            continue
        image = inline.children[0]
        caption = image.attrGet("title")
        if not caption:
            continue
        source = image.attrGet("src")
        if not source.startswith(ASSETS) or not image.content.strip():
            raise ValueError("Captioned figures need local portfolio assets and alt text")
        filename = source.removeprefix(ASSETS)
        opening.hidden = closing.hidden = True
        inline.type = "html_block"
        if filename in diagrams:
            inline.content = figures.flowchart(filename, image.content, caption, diagrams[filename])
        else:
            width, height = image_size(filename, asset_directory)
            inline.content = figures.figure(filename, image.content, caption, width, height, lazy=True, wide=wide)

    if lead:
        # Give readers the opening paragraph before the lead screenshot.
        position = next((i + 1 for i, token in enumerate(tokens)
                         if token.type == "paragraph_close" and token.level == 0), 0)
        image = Token("html_block", "", 0)
        image.content = figures.figure(lead["image"], lead["alt"], lead["caption"], lead["width"], lead["height"], wide=wide)
        tokens.insert(position, image)
    return Markup(MARKDOWN.renderer.render(tokens, MARKDOWN.options, environment))


def read_entry(source, slug, collection, templates, asset_directory):
    if not NAME.fullmatch(slug):
        raise ValueError(f"Invalid URL slug {slug!r} in {source}")
    opening, frontmatter, body = source.read_text(encoding="utf-8").split("+++", 2)
    if opening.strip():
        raise ValueError(f"Expected TOML front matter in {source}")

    entry = {"date": None, "stack": None, "image": None, "parent": None, "updates": []}
    entry.update(tomllib.loads(frontmatter))
    entry.update(path=f"/{slug}.html", slug=slug, template="layouts/entry.html", collection=collection)
    if not all(isinstance(entry.get(key), str) and entry[key].strip() for key in ("title", "description")):
        raise ValueError(f"Add a title and description to {source}")
    if collection == "projects":
        if type(entry.get("order")) is not int or not entry["stack"]:
            raise ValueError(f"Add a stack and integer order to {source}")
    elif collection in {"updates", "writing"} and type(entry["date"]) is not date:
        raise ValueError(f"Add an unquoted ISO date to {source}")

    if entry["image"]:
        if not entry.get("alt") or not entry.get("caption"):
            raise ValueError(f"Add screenshot alt text and a caption to {source}")
        entry["width"], entry["height"] = image_size(entry["image"], asset_directory)
    entry["body"] = render_body(body, entry, templates, asset_directory)
    return entry


def read_entries(directory, collection, templates, asset_directory):
    return [
        read_entry(source, source.stem, collection, templates, asset_directory)
        for source in sorted(directory.glob("*.md"))
    ]


def read_projects(directories, templates, asset_directory):
    projects, updates = [], []
    for directory in directories:
        source = directory / "index.md"
        if directory.is_symlink() or not source.is_file() or source.is_symlink():
            raise ValueError(f"Expected a project folder with index.md at {directory}")
        project = read_entry(source, directory.name, "projects", templates, asset_directory)
        project_updates = read_entries(directory / "updates", "updates", templates, asset_directory)
        for update in project_updates:
            if "project" in update:
                raise ValueError(f"{directory}/updates/{update['slug']}.md: the folder sets the parent project")
            update["parent"] = project
        project["updates"] = sorted(project_updates, key=update_order)
        projects.append(project)
        updates.extend(project_updates)
    return sorted(projects, key=lambda entry: entry["order"]), sorted(updates, key=update_order)


def update_order(entry):
    return -entry["date"].toordinal(), entry["slug"]
