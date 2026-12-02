---
title: Entropy
weight: 0
bookCollapseSection: true
cascade:
  type: docs
---

[Entropy](https://entropy.tools/) is an Ergohaven application for configuring devices with a compatible Vial-QMK or Vial-RMK interface on Windows, macOS and Linux

This documentation covers Entropy 0.7 and shared application tools rather than every model-specific keyboard setting

{{< cards cols="2" >}}
  {{< card link="getting-started" title="Getting started" subtitle="Installation, connection and your first assignment" >}}
  {{< card link="layouts" title="Layout" subtitle="Keys, layers, backups and the indicator" >}}
  {{< card link="universal-symbols" title="Universal Symbols" subtitle="Punctuation in English and Russian layouts" >}}
  {{< card link="macros-and-combos" title="Macros and combinations" subtitle="Macros, Tap Dance and Combos" >}}
  {{< card link="advanced" title="Advanced" subtitle="Text Expander, Typing Trainer and Key Overrides" >}}
  {{< card link="settings" title="Settings" subtitle="Application preferences, legends and updates" >}}
  {{< card link="troubleshooting" title="Troubleshooting" subtitle="Connection, import and diagnostics" >}}
{{< /cards >}}

## Compatibility

To edit a layout, connect a device with a compatible Vial interface over USB or a Bluetooth connection supported by its firmware

Available actions, layer count, Macros, Tap Dance, Combos, Key Overrides and Universal Symbols depend on firmware — installing Entropy 0.7 does not add these capabilities to a device

Text Expander and Typing Trainer run on the computer and are documented separately from keyboard capabilities

## Moving to 0.7

When upgrading from 0.6.0, [download the application manually](https://github.com/ergohaven/entropy/releases/tag/v0.7) and replace the old build — the 0.6.0 updater does not recognize the two-component `v0.7` tag

Save your layout as `.entlayout` and export application settings before updating
