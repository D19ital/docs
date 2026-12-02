---
title: About Entropy
weight: 1
---

Open **Config → About Entropy** to inspect the installed version, platform and application update status

![Entropy 0.7 — about](/images/entropy-0.7/about-en.jpg)

| Item | Purpose |
| --- | --- |
| Version | Installed Entropy version and build identifier |
| Platform | Operating system and build architecture |
| Latest version and status | Update-check result |
| Update file | Package for the selected platform |
| Check | Repeat the check |
| Download | Open the package download |
| Changelog | Open release changes |
| Font licenses | View included font information |

## Updating

Verify the platform before downloading — macOS Apple Silicon and Intel builds differ

Upgrading **from 0.6.0 to 0.7 requires a manual download** from [GitHub Releases](https://github.com/ergohaven/entropy/releases/tag/v0.7), because the 0.6.0 updater does not understand the two-component release tag

On Linux, the in-app updater selects AppImage — update native packages through the package manager

A download button does not confirm installation — check the installed version again after replacing the application

## Development updates

The **rynk** toggle selects development updates — leave it off for normal use unless you need a specific test build

Entropy and keyboard firmware updates are separate operations — device information is under [Layout → About device](../../layouts/#about-device)
