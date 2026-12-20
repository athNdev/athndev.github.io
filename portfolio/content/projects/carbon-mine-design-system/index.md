+++
title = "Carbon Mine Design System"
description = "IBM Carbon foundations and agent-assisted UI review across Panel and Desktop."
stack = "UI/UX · Svelte · GPUI"
category = "Design"
order = 3
image = "carbon-design-buttons-light.webp"
alt = "Light preview from the Carbon Panel design reference, showing primary, secondary, tertiary, ghost and danger buttons, with size and loading examples."
caption = "Light-theme button variants, heights and states from the public Carbon Panel design reference."

[elements.status-colour-pairs]
title = "The same server states in light and dark"
caption = "Selected status labels and theme pairs from Carbon Panel. Ratios compare label text with the tag fill and are rounded to one decimal place."

[diagrams."carbon-design-save-outcomes.webp"]
title = "What happens to each draft"
steps = [
  { title = "Save now", description = "Apply the Description change immediately. Memory remains an unsaved draft and the bar stays visible." },
  { title = "Schedule for next restart", description = "Confirm the restart window to queue the eligible Memory change. It takes effect at the next restart." },
  { title = "Undo", description = "Revert the fields that are still in the draft. A saved Description or an already scheduled change stays as it is." },
]

[diagrams."carbon-design-review-workflow.webp"]
title = "From a design change to a reviewed screen"
steps = [
  { title = "Review the shared design", description = "Check the shared styles, the component examples and the screen being changed. Specify the primary task, visible states and keyboard path." },
  { title = "Change the shared reference first", description = "If the current component cannot support the design, update its code, public examples and tests together." },
  { title = "Implement in each product", description = "Reuse the Svelte component in Panel. In Desktop, build the native control in GPUI using the documented Panel styles. Review changes to those shared styles separately." },
  { title = "Review the running interface", description = "Test the proposed change in the running product. Check both themes, control states, keyboard focus and layout. Run automated checks before merging." },
]
+++

[Carbon Panel](/carbon-panel.html) owns the shared design reference for Panel and [Carbon Desktop](/carbon-desktop.html). I adapted [IBM Carbon](https://www.carbondesignsystem.com/getting-started/about-carbon/) for Panel’s web interface. Desktop uses the same design ideas in a native launcher with its own controls and layout.

## From IBM Carbon to Carbon Mine

The first Carbon Panel redesign built on the fork of DiscoPanel and used IBM Carbon’s community Svelte implementation and icon package alongside local components. It adopted the v11 Gray 100 palette, IBM Plex Sans and Mono, square corners and a left-edge selection indicator. [IBM Carbon source and licence](https://github.com/carbon-design-system/carbon) · [IBM Carbon’s Svelte library](https://github.com/carbon-design-system/carbon-components-svelte) · [Original Panel redesign](https://github.com/carbon-mine/carbonpanel/pull/9) · [Packages used in the redesign](https://github.com/carbon-mine/carbonpanel/blob/5f41fc9c0ed36171ffbaefe1d86720c34263d2cc/web/mineserver/package.json)

I set up shared styles in Panel and wrote the design guide. Light and dark themes use the same named settings for surfaces, text, focus, borders and status. The current guide specifies Inter, JetBrains Mono, square corners and a four-pixel spacing scale. [Shared styles and design guide changes](https://github.com/carbon-mine/carbonpanel/pull/318) · [Panel design guide](https://github.com/carbon-mine/carbonpanel/blob/main/docs/design-system/README.md)

### Buttons that show which action matters

![Dark Panel button specimen with numbered groups for emphasis, control sizes and disabled or loading states.](/assets/portfolio/carbon-design-buttons-dark.webp "Annotated dark specimen from Panel’s public design reference. The light specimen above has the same groups.")

1. **Emphasis.** A blue fill picks out the main action, such as **Create Server**. A neutral fill or text treatment gives supporting actions less weight. The red fill is reserved for an irreversible action, with a label that says what will happen.
2. **Size.** The 40 px control is the default. Panel also defines 32, 48 and 64 px heights. The same height token makes an icon-only action square, so it can sit next to a labelled action at the same height.
3. **Busy and focus.** While a request is in flight, the component blocks another activation, exposes the busy state and draws a spinner in the label colour so it stays visible against the fill. Keyboard focus uses a separate outline. Hover and press change the fill without taking over that focus cue.

[Button implementation](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/components/carbon/CarbonButton.svelte) · [Button reference](https://carbonpanel.dev/design-system/#c-button)

## States and consequences in Panel

I reused the same headers and controls across the dashboard, server pages, settings and Modpack Studio. The dashboard shows the hierarchy in context: one primary action, quieter supporting controls and text labels for server states. [Where Panel uses the shared controls](https://github.com/carbon-mine/carbonpanel/pull/348) · [Component reference](https://carbonpanel.dev/design-system/#components)

![Panel showcase dashboard with a cluster heading, a Create Server action and servers grouped by state.](/assets/portfolio/carbon-panel.webp "The public Panel showcase puts the shared header, primary action and labelled status tags together on an operator’s dashboard.")

### Status tags that can be read without colour

The dashboard and server pages use the same mapping between state, label and tone. **Starting** is blue while **Running** is green. **Stopped** and **Unknown** both use gray, so the word is essential. Each tone has a separate text and fill pair in each palette. Panel’s test checks these pairs against a 4.5:1 contrast threshold. [Server state mapping](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/features/servers/presentation.ts) · [Contrast test](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/design-system/tokens.test.ts)

```article-element status-colour-pairs
```

The 20 px tag can sit inside a dense table row. The 24 px version has more room beside a page title. A plain status tag is text. When used as a removable filter, the component adds a separate button with the accessible name “Remove filter”. [Tag reference](https://carbonpanel.dev/design-system/#c-tag)

![Panel status-tag specimens in multiple colours, with example text and two heights.](/assets/portfolio/carbon-design-status-tags.webp "The Panel reference shows the tag palette and sizes. In the app each tag has a label that describes the resource’s actual state.")

### The save bar separates now from next restart

The floating action bar lists the sections with unsaved edits. Selecting a section name takes the operator back to its settings. In the public specimen below, a Description edit can be applied immediately while a Memory change needs a restart. The specimen says **Save available**. Current Panel calls this action **Save now** and lists which fields can save immediately and which need a restart. [Public specimen](https://carbonpanel.dev/design-system/#c-floating-action-bar) · [Test for immediate and scheduled changes](https://github.com/carbon-mine/carbonpanel/blob/06042b79d76d0bba56041b804ada197e61d5b24a/web/carbon-panel/src/lib/components/carbon/CarbonFloatingActionBar.a11y-dom.test.ts#L1770-L1818)

![Floating action bar specimen for Server Settings with separate Schedule changes, Undo and Save available actions.](/assets/portfolio/carbon-design-action-bar.webp "A public design specimen with example changes. The action labels distinguish what the operator can save now from what needs to be scheduled.")

![Three possible actions for a mixed Description and Memory draft, with the effect of each choice.](/assets/portfolio/carbon-design-save-outcomes.webp "Illustrative mixed draft with no existing scheduled batch. Each row shows a separate choice from the same starting state.")

On narrow screens, the actions stack below the section list. If Memory is the only pending field and needs a restart, the immediate Save action is disabled and scheduling remains available. When unsaved settings block a server action, the bar receives focus and announces the reason. With reduced motion, the explanation still works without the shake. [Action bar implementation](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/components/carbon/CarbonFloatingActionBar.svelte)

## A native interpretation in Desktop

Desktop records which version of Panel supplied its shared styles, brand mark and button example. The launcher uses GPUI, a Rust UI framework, to implement native controls with distinct surfaces, visible selection and explicit status labels. On a wide window, the library and selected instance sit side by side. In a narrow window, the instance opens in its own pane and Back can restore focus to the library. The layout uses compact buttons to keep commands and navigation visually distinct. [Shared files and their source versions](https://github.com/carbon-mine/carbon-desktop/blob/main/design-system/source-lock.json) · [GPUI design notes](https://github.com/carbon-mine/carbon-desktop/blob/main/docs/design/gpui-workspace.md) · [Original Desktop screenshot](https://github.com/carbon-mine/carbon-desktop/blob/991c6776e134486f3b47f2e22bfeeefd03673b33/docs/images/gpui-library.png)

![Native Carbon Desktop library with a selected instance, an underlined workspace tab and compact commands beside the instance details.](/assets/portfolio/carbon-design-desktop-library.webp "Public GPUI development capture with sample instances. The library selection and workspace tab each have their own indicator, and install actions stay with the selected instance.")

## How I use the system with coding agents

When I brief coding agents, I point them to the shared styles, component examples and the affected screen. I specify the primary action, permissions, loading and error states, narrow layouts and keyboard paths. I update shared components before using them on multiple screens, so parallel changes can build on the same code. [Panel design guide](https://github.com/carbon-mine/carbonpanel/tree/main/docs/design-system) · [Example of updating shared components](https://github.com/carbon-mine/carbonpanel/blob/main/docs/plans/design-system-sync.md)

![Four steps for reviewing shared styles, updating components, implementing changes in each product and testing the interface.](/assets/portfolio/carbon-design-review-workflow.webp "How a shared design change goes from reference to a testable screen.")

Panel’s automated checks verify that each shared component has documented options, check colour contrast and run browser accessibility tests. Reviews cover the proposed change in the browser at different sizes and in both themes. Desktop checks the files it copies from Panel and calls for a review in the native app when those files change. [Panel reference test](https://github.com/carbon-mine/carbonpanel/blob/main/scripts/test_design_system_page.py) · [Panel CI](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/ci.yml) · [Desktop CI](https://github.com/carbon-mine/carbon-desktop/blob/main/.github/workflows/desktop-ci.yml)

Each product builds independently. A shared colour change only reaches controls that use that colour token. Panel still has hard-coded colours and product-specific controls that need screen-by-screen review. [How shared changes reach each product](https://carbonpanel.dev/design-system/#workflow)
