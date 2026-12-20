# athn.dev

Source for [athn.dev](https://athn.dev/). Edit the Markdown, images and templates in [`portfolio/`](portfolio/), using the [authoring guide](portfolio/README.md).

[GitHub Actions](.github/workflows/pages.yml) builds the site on pull requests and publishes the generated artifact from `main`. Netlify builds the same static output and hosts the existing Contact functions in `netlify/functions/`. The legacy share image lives in `compat/content/` and is published at its original URL.
