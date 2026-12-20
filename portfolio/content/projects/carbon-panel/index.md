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

Carbon Panel manages Minecraft servers on self-hosted Docker infrastructure. As maintainer, I designed the dashboard and server settings, implemented staged updates with rollback, and built the release validation pipeline.

## Run servers across Docker hosts

The Go controller manages server containers and persistent data. The SvelteKit dashboard shows host capacity and server state for local and remote Docker hosts. From a server’s page, operators can use the console, choose a loader, edit settings, manage players and files, and restore backups. A hostname-aware Minecraft proxy can route players to different servers through a shared listener.

Freeze and Deep Sleep handle empty servers differently. Freeze suspends the container process and keeps its memory allocated. Deep Sleep stops the container and returns the JVM’s memory to the host. A player login through the proxy wakes a sleeping server, with a cold start after Deep Sleep. Server-list pings leave it asleep. [Sleep and wake guide](https://carbonpanel.dev/docs/guides/sleep-and-wake/) · [Proxy routing](https://carbonpanel.dev/docs/guides/proxy-routing/)

## Carbon design system

I built shared styles and Svelte controls for Panel. The dashboard uses a shared page header and labelled status tags. Server pages, settings and Modpack Studio reuse the header, with padding set by the app shell. [Shared styles and controls](https://github.com/carbon-mine/carbonpanel/pull/318) · [Where Panel uses them](https://github.com/carbon-mine/carbonpanel/pull/348)

The tokens give the light and dark palettes the same named roles for surfaces, text, actions and status. A four-pixel spacing scale and shared control heights keep dense screens aligned. The button component also defines focus, disabled and loading behaviour in one place. Token tests check contrast for key text, controls and status tags in both palettes. [Token tests](https://github.com/carbon-mine/carbonpanel/blob/main/web/carbon-panel/src/lib/design-system/tokens.test.ts)

Panel adapts IBM Carbon in its own Svelte components. The design reference identifies hard-coded colours for migration screen by screen. [Carbon Panel design reference](https://carbonpanel.dev/design-system/) · [Carbon Mine Design System case study](/carbon-mine-design-system.html)

## Stage a change while players are online

Operators can stage supported settings, files, mods and datapacks in one open batch per server. The available windows depend on the items: next restart, when empty or a specific time. **Scheduled update** lets operators review items, remove changes or move the batch to another window. The live configuration stays in effect until the batch applies.

![Server Configuration showing a proposed MOTD change and the Next restart, When empty and Pick a time options.](/assets/portfolio/carbon-panel-staged.webp "The server’s message of the day is staged here. The operator chooses when it takes effect.")

The controller stages files on the server’s node and refuses staging if its storage is unavailable. Before applying, it checks for changes to the live files. A running server saves its world and restarts once. A stopped or deep-sleeping server can receive the batch without booting. If the batch fails to apply, including a failed container start, the controller restores the prior files and configuration and keeps the batch open for review. [Staged updates guide](https://carbonpanel.dev/docs/guides/staged-updates/)

## Build packs and inspect worlds

Modpack Studio lets an operator start from an existing pack or build one, choose dependency versions and client/server sides, and export or deploy the result. The panel can also install datapacks separately for a world.

![Modpack Studio showing installed mods with version and side selectors and controls for exporting a pack.](/assets/portfolio/carbon-panel-studio.webp "Modpack Studio with per-mod versions and client or server targeting visible.")

World Library keeps reusable world revisions. World View renders the terrain from a saved world for inspection inside the panel.

![World View showing a rendered Minecraft world with terrain and map controls inside Carbon Panel.](/assets/portfolio/carbon-panel-world.webp "A saved world open in World View.")

## Backup checks and retention

I added integrity checks to reject damaged archives before a restore replaces world data. I also made retention configurable per backup task, so frequent world backups and full backups can follow separate schedules. [Backup guide](https://carbonpanel.dev/docs/guides/backups/) · [Integrity and retention changes](https://github.com/carbon-mine/carbonpanel/pull/119)

## From pull request to release

CI runs the Go suite and selected race-detector tests, checks that the backend builds for Windows and runs a Windows file-handling suite. Separate frontend jobs check the SvelteKit UI, including browser accessibility. [CI workflow](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/ci.yml)

The release workflow builds five native bundles for Linux and macOS on x64 and ARM64, and Windows on x64. It verifies the bundles before assembling the Linux amd64 and arm64 container image. Publication checks the versioned image’s digest and both architectures before updating the Stable image tags. The Nightly workflow checks a separate image on GitHub Container Registry and Docker Hub and updates the Nightly documentation. The public version index identifies the source revision and container image for each channel. [Stable release workflow](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/release.yml) · [Nightly workflow](https://github.com/carbon-mine/carbonpanel/blob/main/.github/workflows/cd.yml) · [Public version index](https://carbonpanel.dev/version-index.json)

Carbon Panel’s own code uses MPL-2.0. Inherited DiscoPanel material retains its MIT licence.

[Project site](https://carbonpanel.dev/) · [Installation and operator guides](https://carbonpanel.dev/docs/) · [Source and releases](https://github.com/carbon-mine/carbonpanel)
