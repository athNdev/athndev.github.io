"""Publish original media, design assets and derived images at stable URLs."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import shutil

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ASSETS = "/assets/portfolio/"
MEDIA = ROOT / "media"
DESIGN_ASSETS = ROOT / "design" / "assets"
DISPLAY_FONT = ROOT / "design" / "fonts" / "AtkinsonHyperlegibleNext.ttf"


def versioned_asset(filename):
    data = (DESIGN_ASSETS / filename).read_bytes()
    return f"{ASSETS}{filename}?v={sha256(data).hexdigest()[:12]}"


def publish_assets(output, project_directories):
    target = output / ASSETS.strip("/")
    target.mkdir(parents=True)
    image_extensions = {".jpg", ".png", ".webp"}
    media_directories = [MEDIA, *(project / "media" for project in project_directories)]
    directories = [(directory, image_extensions) for directory in media_directories]
    directories.append((DESIGN_ASSETS, {".css", ".js"}))
    originals = {}
    for directory, suffixes in directories:
        if directory.is_symlink() or (directory in media_directories and directory.parent.is_symlink()):
            raise ValueError(f"Asset directories must be local, got {directory}")
        if not directory.exists() and directory in media_directories:
            continue
        for source in sorted(directory.iterdir()):
            if not source.is_file() or source.is_symlink():
                raise ValueError(f"Expected a regular asset file, got {source}")
            if source.suffix not in suffixes or not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", source.stem):
                raise ValueError(f"Invalid public asset filename {source.name!r} in {directory}")
            if source.name in originals:
                raise ValueError(f"Duplicate public asset {source.name}: {originals[source.name]} and {source}")
            originals[source.name] = source
            shutil.copy2(source, target / source.name)
    return responsive_images(target)


def image_size(filename, asset_directory):
    if Path(filename).name != filename or Path(filename).suffix not in {".png", ".jpg", ".webp"}:
        raise ValueError(f"Expected a local image filename, got {filename!r}")
    with Image.open(asset_directory / filename) as image:
        return image.size


def wrap(draw, text, font, max_width):
    lines = [""]
    for word in text.split():
        candidate = f"{lines[-1]} {word}".strip()
        if lines[-1] and draw.textlength(candidate, font=font) > max_width:
            lines.append(word)
        else:
            lines[-1] = candidate
    return "\n".join(lines)


def save_diagram(filename, diagram, output):
    if not re.fullmatch(r"[a-z0-9-]+\.webp", filename):
        raise ValueError(f"Expected a local WebP diagram filename, got {filename!r}")
    ink, muted, blue, rule = "#212423", "#565e58", "#2454a6", "#c9c7bc"
    body_font = ImageFont.truetype(DISPLAY_FONT, 36)
    label_font = ImageFont.truetype(DISPLAY_FONT, 43)
    title_font = ImageFont.truetype(DISPLAY_FONT, 54)
    canvas = Image.new("RGB", (1200, 1))
    measure = ImageDraw.Draw(canvas)
    rows = []
    for step in diagram["steps"]:
        description = wrap(measure, step["description"], body_font, 880)
        rows.append((step["title"], description, 145 + 42 * description.count("\n")))
    canvas = Image.new("RGB", (1200, 167 + sum(row[2] for row in rows)), "#fcfbf7")
    draw = ImageDraw.Draw(canvas)
    draw.text((76, 55), diagram["title"], font=title_font, fill=ink)
    top = 141
    for index, (title, description, height) in enumerate(rows, 1):
        draw.line((76, top, 1124, top), fill=rule, width=2)
        draw.text((78, top + 26), f"{index}.", font=label_font, fill=blue)
        draw.text((155, top + 26), title, font=label_font, fill=ink)
        draw.multiline_text((155, top + 83), description, font=body_font, fill=muted, spacing=6)
        top += height
    destination = output / ASSETS.strip("/") / filename
    if destination.exists():
        raise ValueError(f"Diagram collides with public asset {filename}")
    canvas.save(destination, quality=94, method=6)


def home_card(entry):
    """Give the site card a larger type hierarchy for small previews."""
    card = Image.new("RGB", (1200, 630), "#fbf8f1")
    draw = ImageDraw.Draw(card)
    title_font = ImageFont.truetype(DISPLAY_FONT, 104)
    description_font = ImageFont.truetype(DISPLAY_FONT, 40)
    domain_font = ImageFont.truetype(DISPLAY_FONT, 34)
    heading = wrap(draw, entry["title"], title_font, 1008)
    description = wrap(draw, entry["description"], description_font, 1008)
    position = (96, 144)
    title_bottom = draw.multiline_textbbox(position, heading, font=title_font)[3]
    description_position = (99, title_bottom + 24)
    if draw.multiline_textbbox(description_position, description, font=description_font)[3] > 430:
        raise ValueError("Homepage share card text exceeds its text area")
    draw.multiline_text(position, heading, font=title_font, fill="#212423")
    draw.multiline_text(description_position, description, font=description_font, fill="#484d49")
    draw.line((98, 459, 1102, 459), fill="#d9d4c9", width=3)
    draw.text((99, 484), "athn.dev", font=domain_font, fill="#2454a6")
    return card


def social_card(entry, output):
    if entry["path"] == "/":
        card = home_card(entry)
        destination = output / ASSETS.strip("/") / "social" / "home.jpg"
        destination.parent.mkdir(parents=True, exist_ok=True)
        card.save(destination, quality=88, optimize=True)
        revision = sha256(destination.read_bytes()).hexdigest()[:12]
        entry["social"] = f"{ASSETS}social/home.jpg?v={revision}"
        entry["social_alt"] = f"{entry['title']}. {entry['description']}"
        return

    card = Image.new("RGB", (1200, 630), "#fcfbf7")
    draw = ImageDraw.Draw(card)
    draw.line((70, 64, 1130, 64), fill="#d8dad4", width=2)
    draw.text((70, 91), "athn.dev", font=ImageFont.truetype(DISPLAY_FONT, 28), fill="#2454a6")
    title_font = ImageFont.truetype(DISPLAY_FONT, 63)
    description_font = ImageFont.truetype(DISPLAY_FONT, 29)
    text_width = 545 if entry["image"] else 1040
    heading = wrap(draw, entry["title"], title_font, text_width)
    draw.multiline_text((70, 181), heading, font=title_font, fill="#212423", spacing=11)
    _, _, _, title_bottom = draw.multiline_textbbox((70, 181), heading, font=title_font, spacing=11)
    description = wrap(draw, entry["description"], description_font, text_width)
    description_position = (72, title_bottom + 32)
    if draw.multiline_textbbox(description_position, description, font=description_font, spacing=9)[3] > 558:
        raise ValueError(f"Social card text is too long for {entry['path']}")
    draw.multiline_text(description_position, description, font=description_font, fill="#616462", spacing=9)

    social_alt = f"{entry['title']}. {entry['description']}"
    if entry["image"]:
        with Image.open(output / ASSETS.strip("/") / entry["image"]) as screenshot:
            screenshot = ImageOps.contain(screenshot.convert("RGB"), (465, 390))
            x, y = 660, (630 - screenshot.height) // 2
            draw.rectangle((x - 1, y - 1, x + screenshot.width, y + screenshot.height), outline="#d8dad4")
            card.paste(screenshot, (x, y))
        social_alt += f" {entry['alt']}"

    entry["social"] = f"{ASSETS}social/{entry['slug']}.jpg"
    entry["social_alt"] = social_alt
    destination = output / entry["social"].lstrip("/")
    destination.parent.mkdir(parents=True, exist_ok=True)
    card.save(destination, quality=88, optimize=True)


def responsive_images(target):
    """Export viewport-sized copies when they materially reduce image transfer."""
    # Cached pages may still request these candidates. New pages use the smaller masters.
    legacy_widths = {
        "carbon-design-desktop-library.webp": (320, 480, 720),
        "carbon-desktop-instance-setup.webp": (320,),
    }
    sources = {}
    for source in sorted(target.glob("*.webp")):
        original_bytes = source.stat().st_size
        legacy = legacy_widths.get(source.name, ())
        if not legacy and original_bytes < 24_000:
            continue
        with Image.open(source) as image:
            candidates = []
            for width in legacy or (320, 480, 600, 720, 960, 1080):
                if width >= image.width:
                    break
                height = round(width * image.height / image.width)
                scaled = image.resize((width, height), Image.Resampling.LANCZOS)
                buffer = BytesIO()
                method = 6 if width in (600, 1080) else 4
                scaled.save(buffer, format="WEBP", quality=90, method=method, icc_profile=image.info.get("icc_profile", b""))
                # The largest preview can still spare a full-resolution request on high-DPI displays.
                max_fraction = 0.95 if width == 1080 else 0.88
                if not legacy and buffer.tell() > original_bytes * max_fraction:
                    continue
                filename = f"{source.stem}-{width}.webp"
                destination = target / filename
                if destination.exists():
                    raise ValueError(f"Responsive variant collides with public asset {filename}")
                destination.write_bytes(buffer.getvalue())
                candidates.append(f"{ASSETS}{filename} {width}w")
            if candidates and not legacy:
                candidates.append(f"{ASSETS}{source.name} {image.width}w")
                sources[source.name] = ", ".join(candidates)
    return sources
