+++
title = "Carbon Mine Design System"
description = "How IBM Carbon informed Panel and Desktop, and how I keep their UI consistent through shared references, agent workflows and review."
stack = "UI/UX · Svelte · GPUI"
category = "Design"
order = 3
image = "carbon-design-buttons-light.webp"
alt = "Light preview from the Carbon Panel design reference, showing primary, secondary, tertiary, ghost and danger buttons, with size and loading examples."
caption = "Button specimens from the public Carbon Panel design reference. They show the visual contract for the Svelte control."

[elements.status-colour-pairs]
title = "The same server states in light and dark"
caption = "Selected status labels and theme pairs from Carbon Panel. The ratios compare the label with its tag fill, rounded to one decimal place."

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
  { title = "Read the design contract", description = "Start from the source tokens, the documented component and the actual screen. Specify the primary task, visible states and keyboard path." },
  { title = "Change the shared reference first", description = "If the existing primitive cannot express the pattern, update the Panel source, the public component reference and the relevant regression checks." },
  { title = "Implement in each product", description = "Reuse the Svelte component in Panel. For a native Desktop change, work in GPUI against the pinned foundations and review any intended seed refresh separately." },
  { title = "Review the running interface", description = "Check the affected screens at the pull request revision. Review both palettes, action states, focus and layout. Run the product’s CI checks before merging." },
]
+++

I adapted [IBM Carbon](https://www.carbondesignsystem.com/getting-started/about-carbon/) for [Carbon Panel](/carbon-panel.html), a Minecraft server control panel. As the products grew, I wrote down which parts to carry forward. Panel now owns the shared design reference. [Carbon Desktop](/carbon-desktop.html), the native launcher, uses those foundations to give players a familiar hierarchy while keeping its own controls and layout.

## From IBM Carbon to Carbon Mine

IBM’s open-source Carbon Design System grew out of the IBM Design Language. The September 2026 Panel redesign built on the community Svelte implementation and its icon package. It adopted the v11 Gray 100 palette, IBM Plex Sans and Mono, square corners and a left-edge selection indicator. The application being forked was DiscoPanel. The UI used IBM Carbon packages and locally written Svelte components, with the exact dependencies recorded in the merged source. [IBM Carbon source and licence](https://github.com/carbon-design-system/carbon) · [Svelte upstream](https://github.com/carbon-design-system/carbon-components-svelte) · [September redesign](https://github.com/carbon-mine/carbonpanel/pull/9) · [Original dependency manifest](https://github.com/carbon-mine/carbonpanel/blob/5f41fc9c0ed36171ffbaefe1d86720c34263d2cc/web/mineserver/package.json)

In October I established Panel’s own semantic token file and public reference. A rule such as “use the focus ring on an actionable field” can stay the same as the palette changes. The shared roles cover page, card and overlay surfaces, text, focus, boundaries and status. The current Panel guide uses Inter and JetBrains Mono and retains the square geometry and compact spacing from the earlier direction. It documents a four-pixel spacing rhythm and four control heights, with 40 pixels as the default. [October foundation PR](https://github.com/carbon-mine/carbonpanel/pull/318) · [Current design contract](https://github.com/carbon-mine/carbonpanel/blob/main/docs/design-system/README.md)

### Buttons that show which action matters

![Dark Panel button specimen with numbered groups for emphasis, control sizes and disabled or loading states.](/assets/portfolio/carbon-design-buttons-dark.webp "Annotated dark specimen from Panel’s public design reference. The light specimen above has the same groups.")

1. **Emphasis.** A blue fill picks out the main action, such as **Create Server**. A neutral fill or text treatment gives supporting actions less weight. The red fill is reserved for an irreversible action, with a label that says what will happen.
2. **Size.** The 40 px control is the default. Panel also defines 32, 48 and 64 px heights. The same height token makes an icon-only action square, so it can sit next to a labelled action at the same height.
3. **Busy and focus.** While a request is in flight, the component blocks another activation, exposes the busy state and draws a spinner in the label colour so it stays visible against the fill. Keyboard focus uses a separate outline. Hover and press change the fill without taking over that focus cue.

[Button implementation](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/components/carbon/CarbonButton.svelte) · [Button reference](https://carbonpanel.dev/design-system/#c-button)

## States and consequences in Panel

I applied the shared page header and control primitives across Panel’s dashboard, server pages, settings and Modpack Studio. The screen can use one primary action and quieter supporting actions without each page inventing its own sizing or focus treatment. The button component handles busy and disabled states. A status tag pairs foreground and background tokens with a visible label, so an operator can distinguish Running, Stopped or an unknown state without interpreting colour. The public guide shows those roles next to field errors, dialogs and loading states. [Panel adoption](https://github.com/carbon-mine/carbonpanel/pull/348) · [Component reference](https://carbonpanel.dev/design-system/#components)

![Panel showcase dashboard with a cluster heading, a Create Server action and servers grouped by state.](/assets/portfolio/carbon-panel.webp "The public Panel showcase puts the shared header, primary action and labelled status tags together on an operator’s dashboard.")

### Status tags that can be read without colour

The dashboard and server pages use the same mapping between state, label and tone. **Starting** is blue while **Running** is green. **Stopped** and **Unknown** both use gray, so the word is essential. Each tone has a separate text and fill pair in each palette. Panel’s test checks these pairs against a 4.5:1 contrast threshold. [Server state mapping](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/features/servers/presentation.ts) · [Contrast test](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/design-system/tokens.test.ts)

```article-element status-colour-pairs
```

The 20 px tag can sit inside a dense table row. The 24 px version has more room beside a page title. A plain status tag is text. When used as a removable filter, the component adds a separate button with the accessible name “Remove filter”. [Tag reference](https://carbonpanel.dev/design-system/#c-tag)

![Panel status-tag specimens in multiple colours, with example text and two heights.](/assets/portfolio/carbon-design-status-tags.webp "The Panel reference shows the tag palette and sizes. In the app each tag has a label that describes the resource’s actual state.")

### The save bar separates now from next restart

The floating action bar lists the sections with unsaved edits. A section chip returns the operator to its settings. In the public specimen below, a Description edit can be applied immediately while a Memory change needs a restart. The specimen says **Save available**. Current Panel calls this action **Save now** and lists which fields can save immediately and which need a restart. [Public specimen](https://carbonpanel.dev/design-system/#c-floating-action-bar) · [Mixed-state test](https://github.com/carbon-mine/carbonpanel/blob/06042b79d76d0bba56041b804ada197e61d5b24a/web/carbon-panel/src/lib/components/carbon/CarbonFloatingActionBar.a11y-dom.test.ts#L1770-L1818)

![Floating action bar specimen for Server Settings with separate Schedule changes, Undo and Save available actions.](/assets/portfolio/carbon-design-action-bar.webp "A public design specimen with example changes. The action labels distinguish what the operator can save now from what needs to be scheduled.")

![Three possible actions for a mixed Description and Memory draft, with the effect of each choice.](/assets/portfolio/carbon-design-save-outcomes.webp "Illustrative mixed draft with no existing scheduled batch. Each row shows a separate choice from the same starting state.")

On narrow screens, the actions stack below the section list. If Memory is the only pending field and needs a restart, the immediate Save action is disabled and scheduling remains available. When a guarded server action is refused because of unsaved settings, the bar receives focus and announces the reason. With reduced motion, the explanation still works without the shake. [Action bar implementation](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/components/carbon/CarbonFloatingActionBar.svelte)

## A native interpretation in Desktop

Desktop’s design seed records the exact Panel revision and SHA-256 digests for inherited files, including the tokens, brand mark and Svelte button reference. The historical web shell and browser sketches use the CSS foundations. The active launcher implements its own controls in Rust and GPUI, taking over ideas such as divided surfaces, a visible selection marker, explicit status text and a clear next action. On a wide window, the library and selected instance sit side by side. In a narrow window, the instance opens in its own pane and Back can restore focus to the library. The native layout review records why compact actions replaced full-width commands that competed with navigation. [Desktop source lock](https://github.com/carbon-mine/carbon-desktop/blob/main/design-system/source-lock.json) · [GPUI design notes](https://github.com/carbon-mine/carbon-desktop/blob/main/docs/design/gpui-workspace.md) · [Original GPUI capture](https://github.com/carbon-mine/carbon-desktop/blob/991c6776e134486f3b47f2e22bfeeefd03673b33/docs/images/gpui-library.png)

![Native Carbon Desktop library with a selected instance, an underlined workspace tab and compact commands beside the instance details.](/assets/portfolio/carbon-design-desktop-library.webp "Public GPUI development capture with sample instances. The library selection and workspace tab each have their own indicator, and install actions stay with the selected instance.")

## How I use the system with coding agents

I give agents the same starting point I use for review: the source tokens, the component examples and the relevant screen. The task brief identifies the primary action, permissions, loading and error states, narrower layouts and the keyboard path. When a pattern needs to change, the public Panel implementation plan puts the foundation and component work ahead of adopting it on multiple screens. That sequence lets agents working in parallel build on the same landed component. [Panel design contract](https://github.com/carbon-mine/carbonpanel/tree/main/docs/design-system) · [Example rollout plan](https://github.com/carbon-mine/carbonpanel/blob/main/docs/plans/design-system-sync.md)

![Four steps from reading the design contract through shared changes, per-product implementation and UI review.](/assets/portfolio/carbon-design-review-workflow.webp "The design and review workflow, drawn from the Panel guide and Desktop’s contributor instructions.")

Panel CI checks that every shared component export has a reference section with a props table. Token tests check contrast for named pairs, and the frontend workflow includes browser accessibility checks. For visible changes, the contributor guide asks for browser evidence from the exact pull request revision, with the affected states, themes and viewport sizes recorded. Desktop CI verifies the pinned seed’s contents. The Desktop guide calls for another native review when that seed is intentionally refreshed. [Panel reference test](https://github.com/carbon-mine/carbonpanel/blob/main/scripts/test_design_system_page.py) · [Panel CI](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/ci.yml) · [Desktop CI](https://github.com/carbon-mine/carbon-desktop/blob/main/.github/workflows/desktop-ci.yml)

The October foundation PR also records a pinned token snapshot for Carbon Cloud. Snapshots are updated in the consuming repository after review, so Panel can build independently and a token change only reaches screens that use it. Panel still tracks literal colours and product-specific controls that need individual review. The reusable pieces are the tokens, documented behaviour and review evidence. Each product owns its implementation. [Public foundation PR](https://github.com/carbon-mine/carbonpanel/pull/318) · [Change and propagation workflow](https://carbonpanel.dev/design-system/#workflow)
