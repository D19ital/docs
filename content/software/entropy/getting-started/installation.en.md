---
title: Installation
weight: 1
aliases:
  - /software/entropy/installation/
---

Download the file for your platform from [Entropy 0.7](https://github.com/ergohaven/entropy/releases/tag/v0.7)

| System | Build |
| --- | --- |
| Windows x86_64 | Portable `.exe` |
| macOS Apple Silicon | `macos-arm64.dmg` |
| macOS Intel | `macos-x86_64.dmg` |
| Linux x86_64, glibc 2.35 or newer | AppImage, `.deb`, `.rpm` or `.pkg.tar.zst` |

## Windows

1. Save the `.exe` in a permanent folder
2. Run the application
3. If Windows shows a warning, verify the file source — continue only for a build downloaded from the official release

No installation is required, but [Microsoft Visual C++ v14 x64 Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) may be needed

## macOS

1. Choose `arm64` for Apple Silicon or `x86_64` for Intel
2. Open the `.dmg` and drag Entropy into **Applications**
3. Launch it from that folder
4. If macOS blocks launch, use **System Settings → Privacy & Security → Open Anyway** for the verified Entropy build

The application is self-signed, not notarized by Apple

Text Expander permissions are configured [separately](../../advanced/text-expander/#macos)

## Linux

Choose AppImage or install a native package with your distribution's package manager: `.deb` for Debian/Ubuntu, `.rpm` for Fedora/openSUSE, or `.pkg.tar.zst` for Arch

For AppImage, allow execution in file properties or run the following command using the downloaded filename:

```bash
chmod +x entropy-*.AppImage
```

Launch the AppImage from a local folder

If device access is denied, open **Config → App settings → Vial access**, install the udev rules and reconnect the device — do not run Entropy as root for normal use

[GNOME/IBus Text Expander setup](../../advanced/text-expander/#linux-gnomeibus) is separate from Vial access rules

## Updating Entropy

Upgrading from **0.6.0 to 0.7 requires a manual download** — the 0.6.0 updater does not recognize `v0.7`

1. Save `.entlayout` through **Layout → Export layout**
2. Export preferences in **Config → App settings**
3. Fully quit Entropy, including its background process
4. Download the 0.7 build for your platform and replace the application, or update the native package
5. Launch Entropy and check the version in **Config → About Entropy**

See [About Entropy](../../settings/about/) for application update checks and [About device](../../layouts/#about-device) for device firmware

## Removal

Quit Entropy and remove the portable `.exe`, AppImage or application from **Applications** — uninstall native Linux packages with your package manager

User preferences and Text Expander rules are stored separately and are not removed with the application file
