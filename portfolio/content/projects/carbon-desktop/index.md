+++
title = "Carbon Desktop"
description = "Rust and GPUI launcher for Minecraft Java, in development."
stack = "Rust · GPUI"
order = 2
repository = "https://github.com/carbon-mine/carbon-desktop"
language = "Rust"
featured = true
image = "carbon-desktop.webp"
alt = "Carbon Desktop Home with recent Minecraft instances and a selected instance’s setup details."
caption = "The Home screen in a development build with sample instances."
+++

I’m developing Carbon Desktop, a native launcher for Minecraft Java Edition. The development build manages a local library and can prepare a vanilla installation. My work focuses on automating modpack synchronisation and isolating running instances.

## Instance setup

The library manages separate profiles with their own game folders, memory settings and starting window sizes. Players can create, edit and clone profiles. The wide desktop layout keeps the library and selected instance visible together. In a narrow window, a dedicated instance view has separate navigation back to the library.

![Carbon Desktop’s wide library with a searchable list of local instances next to actions and setup information for the selected instance.](/assets/portfolio/carbon-desktop-library.webp "The selected instance is open beside the library in the wide layout.")

On the narrower view, **Review install** is the next step for an instance that has no game files. The review lists what the instance needs and its download size before the player starts downloading.

![Narrow Carbon Desktop window showing a vanilla instance marked Setup required, with Review install and details for the managed JDK and game files.](/assets/portfolio/carbon-desktop-instance-setup.webp "A narrow desktop window before preparation. The sample instance has no game files yet.")

The launcher then fetches version files from Mojang and prepares a matching Eclipse Temurin JDK in application storage. Progress and cancellation are available during setup, and installed files can be checked offline later. Local Modrinth pack import reviews a `.mrpack` archive, copies its overrides into a separate instance and records the loader or dependencies still required.

## GPUI and the Rust crates

The GPUI application handles the desktop interface. The Rust workspace keeps profiles, Java runtime preparation, vanilla game files and pack import in separate crates. The setup crate coordinates preparation without putting download and installation logic into the GPUI views. The earlier Svelte/Tauri shell remains in the repository as a design reference. Current GPUI builds have native file pickers, keyboard navigation and system, light and dark appearance settings. I cover the pinned Panel foundations and the native adaptation in the [Carbon Mine Design System case study](/carbon-mine-design-system.html#a-native-interpretation-in-desktop).

## Build and fixture checks

Hosted CI builds the GPUI launcher and tests the locked Rust workspace across six targets. Windows and Linux each have x64 and ARM64 lanes, and macOS has Intel and Apple Silicon lanes. The workflow checks the regression matrix and Rust formatting, and runs Clippy. The Windows x64 lane checks GPUI startup and the Windows UI Automation tree. Linux x64 checks its AT-SPI tree under a hosted virtual display. Those checks exercise the launcher and accessibility plumbing on CI runners.

The [December 19 CI run](https://github.com/carbon-mine/carbon-desktop/actions/runs/50486749673) passed on all six targets. The acceptance matrix tracks physical-host journeys separately, including preparing game files and verifying them offline, so the CI result has a specific scope. [Desktop CI workflow](https://github.com/carbon-mine/carbon-desktop/blob/main/.github/workflows/desktop-ci.yml)

## Development preview

The development build implements managed runtime and vanilla file preparation for Windows x64 and Linux x64. The linked acceptance matrix separates fixture and CI evidence from physical-host runs, and does not record a physical Windows or native Linux pass for the tested build. macOS and ARM64 are build targets with runtime work still in progress.

Play opens the setup and account checks. The goal of runtime isolation is to limit what the game process and its mods can access on the player’s host. That work is still in development, along with protected game launch, authenticated multiplayer and complete mod-loader installation.

[Source and project status](https://github.com/carbon-mine/carbon-desktop) · [Documentation](https://carbon-mine.github.io/carbon-desktop/docs/) · [Acceptance matrix](https://github.com/carbon-mine/carbon-desktop/blob/main/docs/acceptance-matrix.md)
