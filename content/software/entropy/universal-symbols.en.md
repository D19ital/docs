---
title: Universal Symbols
weight: 3
---

Universal Symbols are intended to produce the same punctuation in English and Russian OS layouts — unlike a regular symbol, a supported firmware action selects the required combination

{{< callout type="important" >}}
The tab and available actions depend on firmware — Entropy 0.7 provides Universal Symbols categories for compatible QMK and RMK devices, but does not add this capability to every keyboard
{{< /callout >}}

## Assignment

1. Connect the device and select a layer
2. Click the intended key
3. Open **Universal**
4. Choose an available punctuation action
5. Test it in a text editor

A regular key from **Symbols** is not universal just because its label looks the same

## Control actions

Assign these to an accessible layer if your firmware provides them

| Action | Purpose |
| --- | --- |
| `Toggle` | Switch EN/RU and the corresponding firmware state |
| `Sync` | Toggle firmware EN/RU state without changing the OS language |
| `EN` / `RU` | Explicitly select English or Russian mode |
| `macOS` | Switch mapping tables between PC and macOS |

On compatible firmware, assigned symbols and manual control actions can work without keeping Entropy open

If language was changed another way and punctuation becomes incorrect, compare firmware state with the OS language — `Sync` corrects a mismatch rather than performing a normal language switch

Use PC mode on Windows/Linux and the matching macOS mode on macOS if your firmware offers this switch

## Testing

1. Assign Universal `` ` `` and `~`, for example
2. Type them in the English layout
3. Switch to Russian using a supported control action
4. Type the same symbols — the output should match

If it does not, check PC/macOS mode and whether firmware EN/RU state matches the OS layout

On macOS, also verify the ANSI/ISO keyboard type assigned to the intended device in Keyboard Setup Assistant — restart the keyboard after changing its type

## Combos and Tap Dance

Use a Universal action as a Combo output or Tap Dance action only if that firmware's corresponding picker offers it

Universal Symbols support on regular keys does not by itself guarantee support in every additional editor

## If the tab is missing

Check firmware capabilities and version, then reconnect — a missing tab on unsupported firmware is not an Entropy error

The Russian legend profile in [App settings](../settings/#russian-legend-profiles) changes labels, not the input language or Universal Symbols support
