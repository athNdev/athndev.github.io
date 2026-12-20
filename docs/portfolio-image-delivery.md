# Portfolio image fidelity and delivery

## Decision

Keep the Python, Pillow and Jinja pipeline. Serve aspect-preserving, width-based WebP candidates from the same static origin. Match the browser’s advertised slot to the gallery and figure columns, including the image mat. Add 600 px and 1,080 px candidates when the encoding saves bytes against the master. Keep eager priority on the homepage feature, retain lazy loading for inline figures and leave the full-size link on the master. Illustrations that carry the explanation render as HTML text, with separate WebP files for viewing or sharing.

Two public Carbon Desktop captures are unusually good candidates for lossless compression. Both are mostly flat native UI. Re-encoding their public PNGs in lossless WebP preserves every RGB pixel while reducing the served file sizes. The existing full-size URLs and dimensions remain. The smaller masters replace their former lossy preview ladders. The build keeps the four previous derivative URLs available for cached HTML. New pages do not advertise those derivatives.

| Capture | Dimensions | Previous WebP | Lossless WebP |
| --- | ---: | ---: | ---: |
| [Narrow instance setup](https://github.com/carbon-mine/carbon-desktop/blob/991c6776e134486f3b47f2e22bfeeefd03673b33/docs/images/gpui-narrow-instance.png) | 386 × 713 | 25,128 B | 9,434 B |
| [Native library in the design-system case study](https://github.com/carbon-mine/carbon-desktop/blob/991c6776e134486f3b47f2e22bfeeefd03673b33/docs/images/gpui-library.png) | 1,042 × 793 | 47,154 B | 14,572 B |

The 386 px setup screenshot is already the public source’s native size. Its small labels remain limited by the capture and the reduced display width. The full-size link and adjacent text stay available. The Carbon Desktop homepage source has detailed scenery. Lossless WebP of the public 1,266 × 853 PNG was 762,300 B, so keep the existing 161,454 B WebP master and use previews for browsing. The four already-small component specimens stay at source resolution. This audit covered all 13 screenshot or raster illustration masters, six standalone diagram exports, 13 generated JPEG cards and the historical card. The stylesheet’s lighthouse and icons are vector art. The build leaves the diagram exports and social cards alone.

## Codec comparison

Pillow 13.0.0 with libwebp 1.6.0, using the same Lanczos-resized RGB target per row. Each cell shows encoded bytes and the mean of per-channel RGB root-mean-square errors on decode. Lower error indicates a closer numerical match to the resized source. It is sensitive to colour reconstruction and does not measure readability or recover detail from a lossy input. Matched-size crops were also inspected. The social row uses the already delivered JPEG as a reference, so it tests transcoding cost rather than the quality of a freshly rendered card.

| Source and width | WebP Q90 | WebP lossless | AVIF Q88 4:4:4 | JPEG Q88 4:4:4 |
| --- | ---: | ---: | ---: | ---: |
| Carbon Desktop scenery, 720 px | 84,554 / 2.63 | 341,074 / 0 | 97,203 / 1.88 | 117,407 / 2.98 |
| Carbon Panel dashboard, 720 px | 24,662 / 1.42 | 71,122 / 0 | 27,012 / 0.65 | 52,134 / 1.68 |
| Button specimen, 480 px | 10,888 / 3.68 | 21,418 / 0 | 10,439 / 0.74 | 23,313 / 2.18 |
| Save outcomes diagram, 720 px | 32,406 / 1.33 | 84,336 / 0 | 34,268 / 1.17 | 52,414 / 2.03 |
| Homepage share JPEG, 1,200 px | 20,074 / 0.93 | 65,722 / 0 | 22,852 / 1.00 | 41,361 / 0.29 |

AVIF with full chroma sampling improved colour-edge fidelity on the button specimen. At 480 px it did not justify a separate derivative of the existing compact 758 px lossless master. The master is 14,028 B and often serves a high-density screen. AVIF Q84 at 720 px gave 82,201 B and error 2.36 for the Desktop scenery. The gain against same-width WebP was small enough to keep one format ladder. On-page diagram labels are rendered text. Their existing full-size exports are 56–133 KB and remain on demand.

## Tool choices

| Option | Fit for this site |
| --- | --- |
| Pillow and native HTML | Existing tooling covers resizing, lossless WebP, AVIF chroma controls and JPEG encoding. Native `srcset` and `sizes` let browsers pick by layout and display density. `picture` can add a richer format with a fallback if future measurements support maintaining two encodings. [Pillow format controls](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html) · [MDN responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images) · [MDN format support](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types) |
| sharp and libvips | A useful option if batch encoding becomes a build bottleneck or needs additional controls for chroma, effort or near-lossless WebP. It would add a Node/native toolchain here. [sharp outputs](https://sharp.pixelplumbing.com/api-output/) · [sharp performance](https://sharp.pixelplumbing.com/performance/) |
| Google cwebp | Good for focused encoder experiments. It exposes near-lossless preprocessing and `-sharp_yuv` for more accurate RGB-to-YUV conversion. Shipping it would add a separate CI binary. [cwebp flags](https://developers.google.com/speed/webp/docs/cwebp) |
| Eleventy Image | Provides build-time responsive variants, markup and format negotiation via generated `picture` sources. Existing templates already cover the site’s authoring and delivery needs, so switching generators for this plugin would add migration work. [Eleventy Image](https://www.11ty.dev/docs/plugins/image/) |
| Image CDN | On-demand transformations are useful for large or changing libraries. GitHub Pages serves static build output, so adding image transformation externally would add a provider, remote cache policy and an extra origin processing viewer requests. The portfolio can publish all of its candidates at build time. [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Image CDNs](https://web.dev/articles/image-cdns) |

Keep JPEG for Open Graph and Twitter previews at 1,200 × 630. No social asset or URL changes here. Browser AVIF support alone would not establish the same support in social crawlers.

## Browser measurements

The lab used cold Chromium and WebKit contexts against local static HTTP. Test conditions were 320 px at DPR 2, 390 px at DPR 3, 844 px landscape at DPR 2, and 1,440 px at DPR 1 and DPR 2. It covered every route on the 390 px phone and the homepage plus three image-heavy case studies at the other sizes. The test recorded selected candidates and sums of fetched file sizes at navigation and after scrolling images into view. Counts are response bodies with headers and compression overhead excluded. Native lazy-loading thresholds can differ between engines. Loopback timings do not establish real-world LCP or decode performance.

The released 720 px and 1,266 px homepage choices were larger than the tested slots required. The 600 px candidate covers the roughly 270 CSS px slot at DPR 2 and the roughly 522 CSS px desktop slot at DPR 1. The 1,080 px candidate covers roughly 331 CSS px at DPR 3 and 522 CSS px at DPR 2. Measured on both engines, homepage image bytes fell from 84,554 to 64,124 at 320/DPR 2 and desktop/DPR 1, and from 161,454 to 148,884 at 390/DPR 3 and desktop/DPR 2.

| Route at 390 px / DPR 3 | Initial image B, before → after | All image B after scrolling, before → after | All local body B after scrolling, before → after |
| --- | ---: | ---: | ---: |
| Homepage | 161,454 → 148,884 | 161,454 → 148,884 | 184,076 → 171,762 |
| Carbon Desktop | 233,472 → 205,208 | 233,472 → 205,208 | 260,408 → 232,128 |
| Carbon Panel | 67,872 → 62,564 | 182,428 → 145,088 | 213,628 → 176,704 |
| Carbon Mine Design System | 69,718 → 69,718 | 143,212 → 110,630 | 183,385 → 150,539 |

The table is Chromium. The 58 matched measurements across both engines showed no increases in initial or fully scrolled **image** bytes. Pages can receive additional HTML bytes for the longer candidate lists. The local artifact grew from 87 files and 2.44 MB to 98 files and 2.81 MB. Browsers select one candidate per displayed image, so the extra files are a storage and build trade-off. These are controlled lab results, not field latency or device-wide decode measurements.
