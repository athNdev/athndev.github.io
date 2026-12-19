# Portfolio authoring guide

Edit the Markdown and source images in `portfolio/` in [the website repository](https://github.com/athNdev/athndev.github.io). Merging a portfolio change into `main` builds the site and publishes the generated artifact to [athn.dev](https://athn.dev/).

## Source structure

```text
portfolio/
  content/
    projects/<project-slug>/
      index.md      Project title, description and write-up
      media/        Original images used by the project and its updates
      updates/      Optional dated Markdown entries for this project
    profile/        Public résumé Markdown
    writing/        Published posts, when present
  design/
    layouts/        Page skeletons for the homepage, projects, entries and Contact
    partials/       Shared media, project lists, arrows and the lighthouse
    articles/       Opt-in templates scoped to an individual article
    assets/         Shared CSS, theme switch and Contact browser code
    fonts/          Build font and licence
  sitegen/          Markdown and asset rendering, metadata and discovery
  build.py          Local and CI entry point
  dist/            Generated public site, ignored by Git
```

The build publishes each project folder as `/<project-slug>.html` and each update or post as `/<filename>.html`. It serves project images and browser assets from `/assets/portfolio/`, with no project directory in the image URL.

## Choose what to edit

| Change | Source | Where it appears |
| --- | --- | --- |
| Edit or add a project | [`content/projects/`](content/projects/) | Project page and [full project index](https://athn.dev/projects.html). The four lowest `order` values also appear on the homepage. |
| Add a project update | `content/projects/<project-slug>/updates/` | Its own page, the parent project’s updates, the homepage and the Atom feed. |
| Add a blog post | `content/writing/` | Its own page, the homepage’s Writing list and the Atom feed. |
| Edit the public résumé | [`content/profile/resume.md`](content/profile/resume.md) | [`/resume.html`](https://athn.dev/resume.html). Edit this single Markdown file for the public version. This file is the public résumé source. |

Use UTF-8 Markdown with TOML front matter between lines containing `+++`. Each entry has a short `title` and one-sentence `description`. The description supplies page metadata and share-card text, and is also shown in project and update lists. Use lowercase slugs with words separated by hyphens. A project’s slug comes from its folder, such as `example-project/index.md` for `/example-project.html`. A dated entry’s slug comes from its filename. Slugs must be unique across the site. Keep published slugs stable when changing titles or text. `index`, `home`, `projects`, `resume` and `contact` are already reserved or in use. Link between entries with root-relative links such as `[Carbon Panel](/carbon-panel.html)`.

Use level-two Markdown headings (`##`) for the main sections of an article. Two or more sections get an automatic “On this page” index. Section links come from the heading text, with numbered suffixes for repeated headings. Keep published headings stable when their links are in public use.

Write for a public audience. Use sources you can stand behind and say what you built, how it works and where the evidence stops. Keep private contact details, credentials, internal screenshots and confidential datasets out of the public source and generated files. Use screenshots you can publish, or explain the workflow with a diagram and label fictional data.

### Project

Create `content/projects/example-project/index.md`, or edit an existing project’s `index.md` in place. Choose a distinct integer `order` to position it in the list. Software is the default category. Set `category = "Research"` for a research entry. Set `repository` to a public source URL and `language` to the main programming language where applicable for structured data. Both are optional. See [Carbon Desktop](content/projects/carbon-desktop/index.md) for a project with images.

```md
+++
title = "Example Project"
description = "A command-line tool that groups exports by date."
stack = "Python"
order = 7
+++

The tool reads timestamps from an export and places files in dated folders.
```

To change the homepage feature, set `featured = true` on the project with the lead image you want to show and remove the old flag. If multiple projects qualify, the first by ascending `order` wins. This is independent of which four project links appear on the home page.

### Project update

Create `content/projects/example-project/updates/example-project-first-release.md` and use an unquoted ISO date. The project folder determines the parent, so leave out the old `project` field. See the [Carbon Panel 2.2.1 update](content/projects/carbon-panel/updates/carbon-panel-2-2-1.md) for an example with a screenshot.

```md
+++
title = "Example Project first release"
description = "The first release adds a dry-run summary."
date = 2026-12-19
+++

The dry run shows where files would go before moving them.
```

### Blog post

Create `content/writing/grouping-exports.md` and create the directory if needed. A post takes an unquoted ISO date and has no parent project. Keep unpublished drafts outside this public repository. When a post is ready, add its Markdown to `content/writing/` and set its publication date.

```md
+++
title = "Grouping exports by date"
description = "A short note on choosing which timestamp to use."
date = 2026-12-19
+++

An export can carry both a creation time and a time for the underlying event.
```

## Images and diagrams

Put a project’s source screenshots in its `media/` folder, alongside `index.md` and `updates/`. For example, use `content/projects/example-project/media/example-project-dry-run.webp`. For a standalone post or profile image, use the optional `portfolio/media/` folder. The build serves these from `/assets/portfolio/`. Image filenames must be unique across all folders because they share that URL prefix. Use the project name in the filename and keep the case exact in references. Use `.webp` for compressed screenshots, `.png` for lossless detail or `.jpg` for photos. The build reads intrinsic dimensions. Keep enough pixels to make labels legible at full size, trim empty margins and avoid upscaling. For a replacement, keep the existing filename if the image serves the same purpose, or update all references to the new name.

To add a lead project image or an image on a dated entry, put these fields in its front matter. Use the bare asset filename. All three fields are needed when using `image`. The lead project image appears after the opening paragraph. A dated entry’s image follows its text. Both can appear on the page’s share card.

```toml
image = "example-project-dry-run.webp"
alt = "Terminal showing proposed moves for three files."
caption = "The dry run lists each proposed destination before any files move."
```

For an inline screenshot, put this on a line by itself with a blank line on either side. Alt text describes what a reader needs from the image. Use the optional quoted caption to explain what to notice or where the image comes from. A caption makes it a framed figure with its dimensions and a full-size link. A Markdown image without a caption renders as a plain image.

```md
![Terminal showing proposed moves for three files.](/assets/portfolio/example-project-dry-run.webp "The dry run lists each destination before any files move.")
```

The build generates smaller responsive WebP variants for eligible originals when the size savings justify them. The homepage feature and framed screenshots use those variants when available, and framed screenshots link to the original.

For a workflow diagram, add a table like this inside the entry’s front matter, after the ordinary fields and before the closing `+++`. Use a unique lowercase WebP filename. Then reference it as a captioned image in the Markdown body. The build renders a readable HTML list and exports the same steps as a WebP for the full-size link. There is no source image to add for a diagram. See the [OpenAPI timing example](content/projects/api-semantic-extensions/index.md).

```toml
[diagrams."example-project-workflow.webp"]
title = "From export to dated folders"
steps = [
  { title = "Review proposed moves", description = "Read the dry-run summary before applying any changes." },
  { title = "Group the files", description = "Apply the reviewed moves to place files into dated folders." },
]
```

```md
![Two-step workflow showing a dry-run review followed by moving files into dated folders.](/assets/portfolio/example-project-workflow.webp "Illustrative workflow for an example export.")
```

Diagrams and share cards use the bundled [Atkinson Hyperlegible Next font](https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegiblenext) ([licence](design/fonts/OFL.txt)).

## Article-specific elements

Use the existing Markdown figure and diagram formats for shared presentation. For a one-off element, keep its data in the article and its HTML in `design/articles/<slug>/<name>.html`. The build renders it only where the article places an empty `article-element` fence. The HTML is available in the generated page without browser scripts.

The [OpenAPI timing figure](content/projects/api-semantic-extensions/index.md) uses `[elements.timing-check]` to supply `image`, `alt` and `caption` as plain text. Its [article template](design/articles/api-semantic-extensions/timing-check.html) uses the shared flowchart partial and adds the `timing-check` anchor. The underlying diagram data and its full-size export follow the standard diagram workflow.

1. Define `[elements.<name>]` after the main fields in the article’s TOML. Use a lowercase hyphenated name and non-empty text fields. The template reads them from `fields`. Existing front-matter diagrams are available as `diagrams`.
2. Create the matching template under that article’s slug. Use semantic HTML, Jinja’s escaped text output and shared partials where they fit. Keep a bespoke element’s markup local to its own template.
3. At the intended spot in the article, add this empty fence. Each declared element is placed exactly once at the top level. An undeclared, repeated or unused element, or a missing template, fails the build.

````md
```article-element timing-check
```
````

## Build and preview locally

Run these commands from the repository root using Python 3.12 or newer. Create the virtual environment and install dependencies once per checkout. Run the build again after each edit.

### PowerShell on Windows

```powershell
python -m venv portfolio/.venv
.\portfolio\.venv\Scripts\python.exe -m pip install -r portfolio/requirements.txt
.\portfolio\.venv\Scripts\python.exe portfolio/build.py
.\portfolio\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory portfolio/dist
```

### macOS or Linux

```sh
python3 -m venv portfolio/.venv
portfolio/.venv/bin/python -m pip install -r portfolio/requirements.txt
portfolio/.venv/bin/python portfolio/build.py
portfolio/.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory portfolio/dist
```

Open [`http://127.0.0.1:8000/`](http://127.0.0.1:8000/) in a browser. Open the entry from the homepage or project index and check its direct `.html` URL, links and figures. Check the new layout at a narrow viewport and in both themes. The local server can stay running between builds. Use Ctrl+C to stop it. Metadata points to the production URL even in local previews.

The build regenerates ignored `portfolio/dist/` from scratch and checks root-relative links and image references. It writes static HTML, 1,200 × 630 share cards, canonical metadata, structured data, image variants, `sitemap.xml`, allow-all `robots.txt`, the Atom feed at `feed.xml`, and the public agent index at `llms.txt`. Commit the source Markdown and assets. The virtual environment and generated output are ignored.

If the build reports a missing asset, check the filename and case under the project’s `media/` folder, or check the diagram table name if the image is generated. For a project update, check that it lives under the project’s `updates/` folder next to `index.md`. If image names collide, rename one at the source and update its references. If a share card exceeds its text area, shorten the title or description and rebuild. The Contact page uses the live Netlify endpoint. Intercept both Turnstile and the form submission in local browser tests so no email is sent.

## Commit and publish

1. Work on a branch based on the current `origin/main`. For a new branch, run `git fetch origin main` and `git switch -c portfolio/example-project origin/main`.
2. After previewing, stage the files you changed, commit and push. For the example project and image, run `git add -- portfolio/content/projects/example-project/`, `git commit -m "Add the Example Project page"` and `git push -u origin HEAD`.
3. Open a pull request targeting `main` in the website repo. Check the diff and the Pages build, then merge. The workflow builds on pull requests and deploys artifacts from `main`.
4. Follow the matching run in the [Pages deployment workflow](https://github.com/athNdev/athndev.github.io/actions/workflows/pages.yml), then open the changed URLs on [athn.dev](https://athn.dev/). The build output in `portfolio/dist/` is ignored by Git. If a deployment fails transiently, rerun the failed job or dispatch the workflow on `main`. If a build fails, fix the source and push a correction.

The Pages deployment uses the current build as the site. Check external links and plan compatibility before retiring a public URL. Social services can cache older previews after deployment. Check the live page and its `og:image` directly, then request a fresh scrape if the service offers one.

## Hosting compatibility

The build also copies the root `CNAME` and the old share image from `compat/content/og_image.png` to the artifact. Netlify builds the same static output and keeps the existing Contact functions in `netlify/functions/`. The Pages artifact contains the generated static site and compatibility files.

## Screenshot and article sources

- [Carbon Panel dashboard showcase](https://github.com/carbon-mine/carbonpanel/blob/showcase-assets/assets/showcase/showcase-dashboard.png)
- [Carbon Panel's scheduled update, Modpack Studio and World View captures](https://github.com/carbon-mine/carbonpanel/tree/showcase-assets/assets/showcase)
- [Carbon Desktop development preview](https://github.com/carbon-mine/carbon-desktop/blob/main/docs/images/gpui-home.png)
- [Carbon Desktop library capture](https://carbon-mine.github.io/carbon-desktop/library-wide.png)
- [Carbon Desktop instance setup in a narrow GPUI window](https://github.com/carbon-mine/carbon-desktop/blob/main/docs/images/gpui-narrow-instance.png)
- [BettaResume's public product illustration](https://app.bettaresume.com/og.png)
- The BettaResume architecture and BBResque workflow illustrations derive from their respective public project documentation.
