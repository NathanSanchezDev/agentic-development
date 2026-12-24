# AI-assisted development in legacy and restricted environments

Choose one module for the constraint that changes how you work. Add another only if it changes the evidence you need. A locked-down company may run a modern service. A 15-year-old WinForms application may have excellent CI. Treat access, runtime and task as separate decisions.

## Start with your actual situation

| Situation | Module | What to bring back |
| --- | --- | --- |
| No cloud access, no installers or an approved internal model only | [Restricted organizations](restricted-access.md) | An allowed workflow and a named owner for missing evidence |
| Old project files, targeting packs or internal NuGet feeds | [Classic .NET builds](framework-build.md) | A reproducible baseline or a precise setup failure |
| WPF modules, regions and subscribers | [Prism for WPF](prism-wpf.md) | A map of event ownership, navigation and instance lifetime |
| Windows Forms, generated files or a repeated click | [WinForms](winforms.md) | A repeatable UI check and a designer review |
| Existing desktop clients depend on a C# endpoint | [C# HTTP APIs](csharp-api.md) | A compatibility matrix and one consumer-level check |
| The team wants a custom tool for a legacy system | [Internal tools and MCP](internal-tools.md) | A narrow read operation and tests for unsupported requests |

[Watch the talks](talks.md) · [Apply Lauren Tan’s practices](lauren-tan.md) · [Run the WinForms exercise](../examples/winforms-events/README.md) · [Create an environment profile](profile.md)

## Combine only the modules you need

**A bug on a Windows machine you cannot access.** Use the access module and the relevant UI module. Ask a permitted operator to run one action and its control on the same build. Use the two observations to narrow the next check. Keep the original report open if no one can exercise that version.

**A Web API change with no desktop component.** Start with the API module. Identify the oldest supported client and compare its request against the candidate. Add the build module only if the test host cannot start. A missing targeting pack should never turn an API fix into an unplanned migration.

**An internal team exploring agents.** Begin with an already permitted manual check. Run it twice and agree on the evidence it returns. Only then consider a local helper or an MCP adapter. A checklist is enough when no executable integration is allowed.

## Read like an engineer

Before looking at a proposed fix, predict which observation would disprove it. Run the smallest allowed check. Ask a second person to use the same instructions in a clean environment. Record what they needed that you forgot to specify. Turn that gap into a focused improvement and repeat the check.

These modules are independent teaching material. The examples do not describe any reader’s employer, and the linked speakers did not prescribe these exact combinations.
