+++
title = "Carbon Panel"
description = "Go control plane for Minecraft servers across Docker hosts."
stack = "Go · Docker"
order = 1
repository = "https://github.com/carbon-mine/carbonpanel"
language = "Go"
image = "carbon-panel.webp"
alt = "Carbon Panel dashboard showing cluster CPU and memory, host health, and Minecraft servers grouped by status."
caption = "The public showcase dashboard uses the shared page header, action buttons and status tags."
+++

I develop and maintain Carbon Panel, an open-source control panel for Minecraft servers on your own hardware. I designed the dashboard and server settings for local and remote Docker hosts. I built staged updates so administrators can prepare changes while players stay online, with automatic rollback if applying the batch fails. I also built the pipeline that validates releases before publishing them.

## Run servers across Docker hosts

The Go controller manages server containers and persistent data. The SvelteKit dashboard shows host capacity and server state for local and remote Docker hosts. From a server’s page, operators can use the console, choose a loader, edit settings, manage players and files, and restore backups. A hostname-aware Minecraft proxy can route players to different servers through a shared listener.

Freeze and Deep Sleep handle empty servers differently. Freeze suspends the container process and keeps its memory allocated. Deep Sleep stops the container and returns the JVM’s memory to the host. A player login through the proxy wakes a sleeping server, with a cold start after Deep Sleep. Server-list pings leave it asleep. [Sleep and wake guide](https://carbonpanel.dev/docs/guides/sleep-and-wake/) · [Proxy routing](https://carbonpanel.dev/docs/guides/proxy-routing/)

## Carbon design system

I established the shared CSS foundations and brought common controls into Panel’s own Svelte component library. In the dashboard above, the shared page header sets out the title and actions, and status tags put labels such as Running and Stopped beside each server. I adopted the same header across the server, settings and Modpack Studio screens, with the shell handling page padding. [Foundation changes](https://github.com/carbon-mine/carbonpanel/pull/318) · [Panel adoption](https://github.com/carbon-mine/carbonpanel/pull/348)

The tokens give the light and dark palettes the same named roles for surfaces, text, actions and status. A four-pixel spacing scale and shared control heights keep dense screens aligned. The button component also defines focus, disabled and loading behaviour in one place. Token tests check contrast for key text, controls and status tags in both palettes. [Token tests](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/design-system/tokens.test.ts)

The visual language draws on IBM Carbon. This is a working reference for Carbon Panel’s implementation. Some components still use hard-coded colours, which the reference identifies so they can be migrated screen by screen. The Svelte components live in the Panel repository. [Carbon Panel design reference](https://carbonpanel.dev/design-system/) · [Carbon Mine Design System case study](/carbon-mine-design-system.html)

## Stage a change while players are online

An operator can stage supported settings, files, mods and datapacks as one batch. They can review the pending changes and choose the next restart, an empty-server window or a specific time where the chosen items support it. The live server continues using its existing configuration until the batch applies. Each server has one open batch. An operator can open **Scheduled update** to review the items, remove a change or move the batch to a different window.

![Server Configuration showing a proposed MOTD change and the Next restart, When empty and Pick a time options.](/assets/portfolio/carbon-panel-staged.webp "The server’s message of the day is staged here. The operator chooses when it takes effect.")

The controller keeps staged files on the server’s node. That makes the pending batch local to the host that will run it. If the node’s storage is unavailable, staging is refused. Before applying, the controller checks whether the live files have changed since the batch was staged. A running server saves its world and restarts once. A stopped or deep-sleeping server can receive the batch without booting. If the change fails to apply, including when a container fails to start, the panel restores the previous files and configuration and keeps the batch open for review. [Staged updates guide](https://carbonpanel.dev/docs/guides/staged-updates/)

## Build packs and inspect worlds

Modpack Studio lets an operator start from an existing pack or build one, choose dependency versions and client/server sides, and export or deploy the result. The panel can also install datapacks separately for a world.

![Modpack Studio showing installed mods with version and side selectors and controls for exporting a pack.](/assets/portfolio/carbon-panel-studio.webp "Modpack Studio with per-mod versions and client or server targeting visible.")

World Library keeps reusable world revisions. World View renders the terrain from a saved world for inspection inside the panel.

![World View showing a rendered Minecraft world with terrain and map controls inside Carbon Panel.](/assets/portfolio/carbon-panel-world.webp "A saved world open in World View.")

## Backup checks and retention

I added pre-restore integrity checks so Carbon Panel can reject a damaged archive before replacing world data. Retention is scoped to each named backup task. An administrator can keep frequent world backups on a short rotation and retain full backups separately. [Backup guide](https://carbonpanel.dev/docs/guides/backups/) · [Integrity and retention changes](https://github.com/carbon-mine/carbonpanel/pull/119)

## From pull request to release

CI runs the Go suite and selected race-detector tests, checks that the backend builds for Windows and runs a Windows file-handling suite. Separate frontend jobs check the SvelteKit UI, including browser accessibility. [CI workflow](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/ci.yml)

The release workflow builds five native bundles for Linux and macOS on x64 and ARM64, and Windows on x64. It verifies the bundles before assembling the Linux amd64 and arm64 container image. Publication checks the versioned image’s digest and both architectures before rolling the Stable aliases forward. The Nightly workflow qualifies a separate image against both registries and updates its own docs. The public version index records the commit and digest for each channel. [Stable release workflow](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/release.yml) · [Nightly workflow](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/cd.yml) · [Public version index](https://carbonpanel.dev/version-index.json)

Carbon Panel builds on DiscoPanel. Carbon Panel’s own code is MPL-2.0 and inherited DiscoPanel material keeps its MIT license. Stable 2.2.1 corrected the Docker Overrides memory field. The source and releases are under Carbon Mine.

[Project site](https://carbonpanel.dev/) · [Installation and operator guides](https://carbonpanel.dev/docs/) · [Source and releases](https://github.com/carbon-mine/carbonpanel)
