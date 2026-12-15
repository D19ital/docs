---
title: Macros
weight: 1
layout_lightbox: true
---

Macros let you send multiple keystrokes with a single keypress. They can do whatever you need: type entire sentences, repeat routine actions in games, or even help you write code

{{< layout-lightbox src="/images/entropy-0.7/macros-main-en.jpg" alt="Main window of the Entropy macro editor" width="900" >}}

{{< callout type="important" >}}
The editor, slot count and allowed actions depend on firmware — macros are not guaranteed on every Vial device
{{< /callout >}}

<span id="create-and-assign"></span>

{{< details title="Creating a macro" closed="true" >}}

1. Open the **Macros** editor and select an available slot, such as `M0`
2. Enter a recognizable name and optional description
3. Add actions in order
4. Click the target key on the layout and select that slot in the picker's **Macros** tab
5. Wait for writing to finish and test the physical press

{{< /details >}}

## Actions

| Action | Purpose |
| --- | --- |
| `Text` | Enter text |
| `Tap` | Press and release a key |
| `Down` | Press and hold a key |
| `Up` | Release a held key |
| `Delay` | Add a pause in milliseconds |

Pair `Down` with the corresponding `Up` so the sequence does not leave a key held

<span id="example"></span>

{{< details title="Example: typing text" closed="true" >}}

Add `Text: start`, then `Tap: Enter`, then `Text: end` — running the macro in a text editor produces two lines

{{< /details >}}

{{< details title="Example: opening Windows Task Manager" closed="true" >}}

Add these actions in order:

1. `Down` — Left Ctrl
2. `Down` — Left Shift
3. `Tap` — Esc
4. `Up` — Left Shift
5. `Up` — Left Ctrl

Press the assigned key to open Windows Task Manager

{{< /details >}}

{{< details title="Example: launching a program in Windows" closed="true" >}}

To open Notepad, for example, add these actions in order:

1. `Down` — Left Windows key
2. `Tap` — R
3. `Up` — Left Windows key
4. `Delay` — 500 ms to let the **Run** dialog open
5. `Text` — `notepad`
6. `Tap` — Enter

Test the macro with an English keyboard layout. If the **Run** dialog takes longer to open, increase the delay

{{< /details >}}

The editor provides copy, paste, clear and undo controls — back up the layout before clearing a macro you need

A macro is not [Text Expander](../../advanced/text-expander/): a macro is launched by a device assignment, while the expander replaces a typed trigger on the computer
