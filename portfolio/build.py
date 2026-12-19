"""Build the public portfolio from the content in this directory."""
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
import shutil
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from sitegen.assets import ASSETS, publish_assets, save_diagram, social_card, versioned_asset
from sitegen.discovery import FEED_PATH, structured_data, write_discovery
from sitegen.entries import read_entries, read_projects

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
ORIGIN = "https://athn.dev"
NAME = "Atharv Naphade"
PROFILES = {
    "GitHub": "https://github.com/athNdev",
    "LinkedIn": "https://www.linkedin.com/in/atharvnaphade/",
}


def templates_for(image_sources):
    templates = Environment(
        loader=FileSystemLoader(ROOT / "design"),
        autoescape=select_autoescape(),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    templates.filters.update(
        asset=lambda filename: ASSETS + filename,
        display_date=lambda day: day.strftime("%d %b %Y").lstrip("0"),
        versioned_asset=versioned_asset,
    )
    templates.globals.update(feed_path=FEED_PATH, image_sources=image_sources)
    return templates


class PageLinks(HTMLParser):
    """Validate internal links and image alt attributes in the rendered HTML."""

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "img" and "alt" not in attrs:
            raise ValueError("Rendered image lacks alt text")
        references = [attrs.get(name, "") for name in ("href", "src")]
        references.extend(candidate.split()[0] for candidate in attrs.get("srcset", "").split(",") if candidate.strip())
        for reference in references:
            url = urlsplit(reference)
            path = url.path
            if not url.scheme and not url.netloc and path.startswith("/"):
                if not (DIST / path.lstrip("/")).exists():
                    raise ValueError(f"Broken internal reference {path}")


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    content = ROOT / "content"
    project_directories = sorted((content / "projects").iterdir())
    asset_directory = DIST / ASSETS.strip("/")
    templates = templates_for(publish_assets(DIST, project_directories))

    projects, updates = read_projects(project_directories, templates, asset_directory)
    writing = sorted(read_entries(content / "writing", "writing", templates, asset_directory),
                     key=lambda entry: entry["date"], reverse=True)
    profile, = read_entries(content / "profile", "profile", templates, asset_directory)
    project_groups = defaultdict(list)
    for project in projects:
        project_groups[project.get("category", "Software")].append(project)
    project_directory = {
        "path": "/projects.html", "slug": "projects", "title": "All projects",
        "description": f"Software and research projects by {NAME}.",
        "date": None, "image": None, "template": "layouts/projects.html",
        "projects": projects, "groups": list(project_groups.items()),
    }
    home = {
        "featured_project": next((project for project in projects if project.get("featured") and project["image"]), None),
        "path": "/", "slug": "home", "title": NAME,
        "description": "Software engineer based in Newcastle, Australia.",
        "date": None, "image": None, "projects": projects[:4], "updates": updates,
        "writing": writing, "template": "layouts/home.html",
        "profiles": PROFILES,
    }
    contact = {
        "path": "/contact.html", "slug": "contact", "title": "Contact",
        "description": "Contact Atharv Naphade by email form or LinkedIn.",
        "date": None, "image": None, "template": "layouts/contact.html",
    }
    pages = [home, project_directory, profile, *projects, *updates, *writing, contact]
    slugs = {"index"}
    for page in pages:
        if page["slug"] in slugs:
            raise ValueError(f"Duplicate or reserved public page slug: {page['slug']}")
        slugs.add(page["slug"])

    for page in pages:
        for filename, diagram in page.get("diagrams", {}).items():
            save_diagram(filename, diagram, DIST)
    for page in pages:
        social_card(page, DIST)
        template = templates.get_template(page["template"])
        destination = DIST / (page["path"].lstrip("/") or "index.html")
        destination.write_text(template.render(
            origin=ORIGIN, schema=structured_data(page, home, ORIGIN), **page
        ), encoding="utf-8")

    # Keep the legacy social image at its original external URL.
    legacy_image = DIST / "content" / "og_image.png"
    legacy_image.parent.mkdir()
    shutil.copyfile(ROOT.parent / "compat" / "content" / "og_image.png", legacy_image)
    shutil.copyfile(ROOT.parent / "CNAME", DIST / "CNAME")

    write_discovery(DIST, ORIGIN, home, project_directory, profile, pages)
    for destination in DIST.glob("*.html"):
        PageLinks().feed(destination.read_text(encoding="utf-8"))

    (DIST / ".nojekyll").touch()
    print(f"Built and checked {len(pages)} pages in {DIST}")


if __name__ == "__main__":
    build()
