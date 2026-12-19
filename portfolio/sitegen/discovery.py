"""Generate public metadata and discovery files from portfolio entries."""

from datetime import datetime, timezone
from xml.etree import ElementTree

FEED_PATH = "/feed.xml"
LANGUAGE = "en-AU"


def structured_data(page, home, origin):
    url = origin + page["path"]
    site_url = origin + "/"
    person = {
        "@type": "Person",
        "@id": site_url + "#person",
        "name": home["title"],
        "url": site_url,
        "sameAs": list(home["profiles"].values()),
    }
    author = {"@id": person["@id"]}
    site = {
        "@type": "WebSite",
        "@id": site_url + "#website",
        "url": site_url,
        "name": home["title"],
        "description": home["description"],
        "publisher": author,
        "inLanguage": LANGUAGE,
    }
    document = {
        "@type": "WebPage",
        "@id": url + "#page",
        "url": url,
        "name": page["title"],
        "description": page["description"],
        "isPartOf": {"@id": site["@id"]},
        "inLanguage": LANGUAGE,
    }
    graph = [site, person, document]
    if page is home or page.get("collection") == "profile":
        document.update({"@type": "ProfilePage", "mainEntity": author})
    elif page["path"] == "/projects.html":
        document.update({
            "@type": "CollectionPage",
            "hasPart": [{"@id": origin + project["path"] + "#page"} for project in page["projects"]],
        })
    elif page["path"] == "/contact.html":
        document.update({"@type": "ContactPage", "about": author})
    elif page.get("repository"):
        project = {
            "@type": "SoftwareSourceCode",
            "@id": url + "#software",
            "url": url,
            "name": page["title"],
            "description": page["description"],
            "codeRepository": page["repository"],
            "mainEntityOfPage": {"@id": document["@id"]},
        }
        if page.get("language"):
            project["programmingLanguage"] = page["language"]
        if page["image"]:
            project["image"] = origin + "/assets/portfolio/" + page["image"]
        document["mainEntity"] = {"@id": project["@id"]}
        graph.append(project)
    elif page.get("category") == "Research":
        research = {
            "@type": "CreativeWork",
            "@id": url + "#research",
            "name": page["title"],
            "description": page["description"],
            "genre": "Research project",
            "creator": author,
            "mainEntityOfPage": {"@id": document["@id"]},
        }
        document["mainEntity"] = {"@id": research["@id"]}
        graph.append(research)
    elif page["date"]:
        article = {
            "@type": "BlogPosting" if page["collection"] == "writing" else "Article",
            "@id": url + "#article",
            "url": url,
            "headline": page["title"],
            "description": page["description"],
            "datePublished": page["date"].isoformat(),
            "author": author,
            "inLanguage": LANGUAGE,
            "image": origin + page["social"],
            "mainEntityOfPage": {"@id": document["@id"]},
        }
        if parent := page["parent"]:
            fragment = "#software" if parent.get("repository") else "#page"
            article["about"] = {"@id": origin + parent["path"] + fragment}
        document["mainEntity"] = {"@id": article["@id"]}
        graph.append(article)
    return {"@context": "https://schema.org", "@graph": graph}


def write_discovery(directory, origin, home, project_directory, profile, pages):
    sitemap_url = origin + "/sitemap.xml"
    feed_url = origin + FEED_PATH
    site_url = origin + "/"
    (directory / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {sitemap_url}\n", encoding="utf-8", newline="\n"
    )

    lines = [
        f"# {home['title']}", "", f"> {home['description']}", "",
        "Project write-ups, a résumé, release notes and writing.", "",
        "## Site", "", f"- [Portfolio homepage]({site_url})",
        f"- [Full project index]({origin}{project_directory['path']})",
        f"- [Résumé and experience]({origin}{profile['path']})",
        f"- [XML sitemap]({sitemap_url})", f"- [Atom feed]({feed_url})",
    ]
    for title, entries in (
        ("Projects", project_directory["projects"]),
        ("Writing", home["writing"][:10]),
        ("Project updates", home["updates"][:10]),
    ):
        if not entries:
            continue
        lines.extend(("", f"## {title}", ""))
        for entry in entries:
            label = " ".join(entry["title"].split()).replace("\\", "\\\\").replace("]", "\\]")
            description = " ".join(entry["description"].split())
            lines.append(f"- [{label}]({origin}{entry['path']}): {description}")
    (directory / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    items = sorted(
        [*home["writing"], *home["updates"]],
        key=lambda item: (item["date"], item["path"]),
        reverse=True,
    )
    feed = ElementTree.Element("feed", xmlns="http://www.w3.org/2005/Atom", attrib={"xml:lang": LANGUAGE})
    ElementTree.SubElement(feed, "id").text = feed_url
    ElementTree.SubElement(feed, "title").text = f"{home['title']} · Writing and updates"
    ElementTree.SubElement(feed, "link", rel="self", href=feed_url, type="application/atom+xml")
    ElementTree.SubElement(feed, "link", rel="alternate", href=site_url, type="text/html")
    ElementTree.SubElement(ElementTree.SubElement(feed, "author"), "name").text = home["title"]
    # Entries carry calendar dates. Atom anchors them at midnight UTC.
    updated = (f"{items[0]['date'].isoformat()}T00:00:00Z" if items
               else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    ElementTree.SubElement(feed, "updated").text = updated
    for item in items:
        url = origin + item["path"]
        node = ElementTree.SubElement(feed, "entry")
        ElementTree.SubElement(node, "id").text = url
        ElementTree.SubElement(node, "title").text = item["title"]
        ElementTree.SubElement(node, "link", rel="alternate", href=url, type="text/html")
        ElementTree.SubElement(node, "updated").text = f"{item['date'].isoformat()}T00:00:00Z"
        ElementTree.SubElement(node, "summary").text = item["description"]
        ElementTree.SubElement(node, "category", term=item["collection"])
    ElementTree.indent(feed)
    ElementTree.ElementTree(feed).write(directory / FEED_PATH.lstrip("/"), encoding="utf-8", xml_declaration=True)

    sitemap = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in pages:
        url = ElementTree.SubElement(sitemap, "url")
        ElementTree.SubElement(url, "loc").text = origin + page["path"]
    ElementTree.ElementTree(sitemap).write(directory / "sitemap.xml", encoding="utf-8", xml_declaration=True)
