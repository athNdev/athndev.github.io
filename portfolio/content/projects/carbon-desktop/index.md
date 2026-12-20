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

Carbon Desktop is a native Minecraft Java Edition launcher in development. It manages a local instance library and prepares vanilla installations. Naphade’s work focuses on modpack synchronisation and runtime isolation.

## Instance setup

The library manages separate profiles with their own game folders, memory settings and starting window sizes. Players can create, edit and clone profiles. The wide desktop layout keeps the library and selected instance visible together. In a narrow window, a dedicated instance view has separate navigation back to the library.

![Carbon Desktop’s wide library with a searchable list of local instances next to actions and setup information for the selected instance.](/assets/portfolio/carbon-desktop-library.webp "The selected instance is open beside the library in the wide layout.")

For an instance without game files, **Review install** lists the requirements and download size before preparation starts.

![Narrow Carbon Desktop window showing a vanilla instance marked Setup required, with Review install and details for the managed JDK and game files.](/assets/portfolio/carbon-desktop-instance-setup.webp "A narrow desktop window before preparation. The sample instance has no game files yet.")

The launcher then fetches version files from Mojang and prepares a matching Eclipse Temurin JDK in application storage. Progress and cancellation are available during setup, and installed files can be checked offline later. Local Modrinth pack import reviews a `.mrpack` archive, copies its overrides into a separate instance and records the loader or dependencies still required.

## GPUI and the Rust crates

The Rust workspace separates profiles, Java runtime preparation, vanilla game files and pack import. A setup crate coordinates downloads and installation. GPUI handles the native interface, including file pickers, keyboard navigation and system, light and dark appearance. The earlier Svelte/Tauri shell remains a design reference. The pinned Panel foundations and native adaptation are documented in the [Carbon Mine Design System case study](/carbon-mine-design-system.html#a-native-interpretation-in-desktop).

## Build and fixture checks

Hosted CI builds the GPUI launcher and tests the locked Rust workspace on six targets: x64 and ARM64 on Windows and Linux, and Intel and Apple Silicon on macOS. It checks the regression matrix, formatting and Clippy. Windows x64 checks startup and UI Automation. Linux x64 checks AT-SPI under a virtual display.

The [December 19 CI run](https://github.com/carbon-mine/carbon-desktop/actions/runs/50486749673) passed on all six targets. The acceptance matrix tracks physical-host journeys separately, including game file preparation and offline verification. [Desktop CI workflow](https://github.com/carbon-mine/carbon-desktop/blob/main/.github/workflows/desktop-ci.yml)

## Development preview

The development build supports managed runtime and vanilla file preparation on Windows x64 and Linux x64. The acceptance matrix tracks physical-host runs separately from fixtures and CI. It records no physical Windows or native Linux pass for the tested build. macOS and ARM64 runtime support remains in development.

Play opens the setup and account checks. The goal of runtime isolation is to limit what the game process and its mods can access on the player’s host. That work is still in development, along with protected game launch, authenticated multiplayer and complete mod-loader installation.

[Source and project status](https://github.com/carbon-mine/carbon-desktop) · [Documentation](https://carbon-mine.github.io/carbon-desktop/docs/) · [Acceptance matrix](https://github.com/carbon-mine/carbon-desktop/blob/main/docs/acceptance-matrix.md)
