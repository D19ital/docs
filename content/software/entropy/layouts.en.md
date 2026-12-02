---
title: Layout
weight: 2
---

Start with a connected device — its firmware determines the available actions and number of layers

![Entropy 0.7 — key-picker](/images/entropy-0.7/key-picker-en.jpg)

## Key assignment

1. Select the required layer
2. Click a key or available encoder action on the layout
3. Choose an action in the picker or find it using search
4. Wait for writing to finish and test the physical press

For example, searching `caps` finds **Caps Lock** across categories — **Undo** reverses the last supported change

## Picker categories

| Category | Contents |
| --- | --- |
| Basic | Letters, digits, navigation, function keys and numpad |
| Symbols | Regular symbols whose output depends on the OS layout |
| Universal | Punctuation and control actions on supported firmware |
| Mods | Modifiers and layer actions |
| Special | System, media and other supported actions |
| Macros / Tap Dance | Slots provided by firmware |
| Custom | Custom codes from the connected firmware |

Not every category or action is available on every device

## Layers

A layer is a set of assignments for the same physical positions — layer `0` usually serves as the base

Selecting a layer in the editor changes what you edit, not the keyboard's active layer while typing

### Navigation and names

- Use the arrows beside the layer name, the mouse wheel over the layout, or `Left` and `Right`
- Click the layer name to rename it
- Enable layer hover preview in App settings to preview the target of a layer key

### Layer actions

| Action | Purpose |
| --- | --- |
| `MO` | Activate a layer while held |
| `TG` | Toggle a layer |
| `TO` | Move to a specified layer |
| `LT` | Send a key on tap, activate a layer on hold |
| `Inherit` | Skip this position and use a lower active layer's assignment |
| `None` | Perform no action at this position |

Use actions offered by your firmware's picker and keep a way back to the base layer

## Layer operations

**Layout → Layer operations** offers copy, paste, mirror and filling the current layer with **None** or **Inherit**

Export `.entlayout` before bulk changes — filling with **None** disables actions on the selected layer, while **Inherit** keeps lower active layer assignments accessible

## Import and export `.entlayout`

An `.entlayout` file backs up assignments and supported layout settings — it is neither firmware nor an image

### Export

1. Select **Layout → Export layout**
2. Save the file with a recognizable name, such as the device model and date
3. Keep a separate copy before importing or updating firmware

Contents depend on device capabilities — do not treat the file as a universal complete backup of every keyboard setting

### Import

1. Connect the target device
2. Open **Layout → Import layout** and select `.entlayout`
3. Wait for completion without disconnecting the device
4. Read the report for applied, skipped and incompatible sections
5. Check assignments, layer switching and supported additional actions

Entropy creates an automatic backup of the current layout before applying an import

The same model uses exact mapping — transfers between different devices are limited by geometry, action and firmware-setting compatibility

## Image and PDF export

Open **Layout → Export layout image**, select format, theme, key legends, layer names and the required layers, then save

PNG, SVG and PDF are available — use PNG for a simple reference sheet and select the required format in the same window

An image cannot restore keyboard assignments — use `.entlayout` for restoration

Russian legend profiles affect the editor, picker and exported images, see [Settings](../settings/#russian-legend-profiles)

## Layout Indicator

Open **Layout → Layout Indicator** for a separate window showing the active layer and highlighted presses when supported by the device

- Resize the window
- Show pressed keys only or the full layout
- Adjust opacity through the visibility menu
- Use the light/dark theme switch and pin control

The indicator layer may differ from the editor selection — the indicator reflects keyboard activity, while the editor shows the layer being edited

## About device

Open **Layout → About device** to inspect the model and firmware information

Supported firmware update profiles provide installed and latest versions, update status, package name and **Check**, **Download**, **Changelog** controls

If the update profile is unsupported, these rows are not guaranteed on every Vial device

**Download** opens a package download, not automatic flashing — save `.entlayout` and follow your model's instructions on the [Firmware](/firmware/) page

Application updates are separate, under [About Entropy](../settings/about/)
