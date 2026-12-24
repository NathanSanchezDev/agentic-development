# Verify Windows Forms behavior and designer compatibility

Use when a form, user control or data grid behaves differently after a reopen, a binding refresh or an asynchronous callback. Start with the existing framework and designer. Keep a bug fix independent of any modernization decision.

## Inspect the Windows Forms designer and event bindings

Inspect the main partial class, generated designer partial, resources, inherited forms, custom controls and any binding source. Find who constructs the form and whether the caller hides, reuses, closes or disposes it. Trace the event wiring in `InitializeComponent`, constructors, load callbacks and data-binding helpers. A repeated action may enter through both a button and a shortcut.

For a behavior-only fix, keep the change in hand-maintained code whenever possible. If layout or control wiring must change, follow the project’s designer workflow. Review the generated diff and resource changes. Reopen the form in the supported designer, make a reversible change in a scratch copy and check the generated output. A successful build leaves designer compatibility unverified.

## Exercise one click

Run the [package-free Windows lab](../examples/winforms-events/README.md) on a permitted .NET Framework 4.8 build machine. The lab demonstrates why rebinding the same control can multiply callbacks. Its separating test is a second intentional click.

| Observation | Inspect next |
| --- | --- |
| One click, two callbacks on one control | Duplicate wiring in the designer, constructor or rebind path |
| One click, one callback, two calls to the service | The handler, command adapter and retry behavior |
| One callback, one service result, two displayed rows | Binding notifications, row addition and refresh logic |
| A completion updates a different record | Record identity and ordering of in-flight operations |

### Check stale responses and UI thread access

An asynchronous lookup starts on record A. The user selects B before A completes. Use controlled test completions to return B first, then A. Verify the current selection remains B. Also close the form while a request is pending. Check both cancellation and whether the callback touches a disposed control.

Follow the application’s existing UI-thread dispatch pattern. On classic .NET Framework, a recommendation to use `Control.InvokeAsync` is incompatible. Microsoft documents that API for .NET 9 and later. Identify blocking waits and the relevant handle lifetime before choosing an alternative. Do not disable cross-thread checks.

## What to ask the agent for

> Map the control, event owner, binding calls and service boundary. Distinguish generated files from hand-written behavior. Predict the number of callbacks for first bind, rebind and two intentional clicks. Provide a focused test and list the Windows-only checks you could not run.

For a UI change, compare the same screen, DPI, locale and test data before and after. Exercise keyboard navigation and a normal second action. Capture only permitted evidence. An agent without the desktop can prepare this checklist and inspect a returned run record.

Keep the patch if each intended action happens once and the supported designer still opens the affected form. If a broad suppression flag drops legitimate actions, withdraw it and revisit event ownership.

## Sources and reusable material

- [WinForms Expert in dotnet/skills](https://github.com/dotnet/skills/blob/33c0c744b09ba5c8c0f73b0ec12cbedbc8806412/plugins/dotnet-winforms/skills/winforms-expert/SKILL.md) is a public example of encoding designer constraints in skill instructions.
- Microsoft Learn covers [cross-thread calls](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/controls/how-to-make-thread-safe-calls) and [designer differences across framework generations](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/controls-design/designer-differences-framework).
- [WinForms talks and chapter links](talks.md) · [Tan’s runtime verification and visual checks](lauren-tan.md)
