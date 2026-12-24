# One action and two callbacks in WinForms

A panel changes selection from order A to B. After that, a single lookup action calls the service twice. This offline exercise uses a real Windows Forms button, two registration strategies and a recording delegate in place of the service. It includes no production integration.

## Predict before running

Read [Program.cs](Program.cs). In the broken variant, each binding attaches the same handler again. In the candidate, the button owner attaches the handler once and the callback reads the current selection. Predict what a third binding would do in each variant.

| Case | Bindings | Click events | Expected callbacks |
| --- | ---: | ---: | ---: |
| first-bind | 1 | 1 | 1 |
| reproduce-duplicate | 2 | 1 | 2 |
| owned-once | 2 | 1 | 1 |
| two-intentional-clicks | 2 | 2 | 2 |
| bind-without-click | 3 | 0 | 0 |

Each row starts from a new button. A pass on the second row means the test detected the known defect. The adjacent candidate row must show a single callback. The fourth row rejects a fix that suppresses all subsequent clicks. Every callback must carry the most recent selection.

## Run on Windows

Use a permitted Visual Studio Developer PowerShell with MSBuild and .NET Framework 4.8 reference assemblies. From the repository root, run the following commands. The [classic project](WinFormsEvents.csproj) has no NuGet dependencies and performs no restore.

```powershell
MSBuild.exe .\examples\winforms-events\WinFormsEvents.csproj /t:Rebuild /p:Configuration=Release /nologo
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
& .\examples\winforms-events\bin\Release\WinFormsEvents.exe
if ($LASTEXITCODE -ne 0) { throw "Unexpected callback count or selection" }
```

Expect five PASS rows and exit 0. If [the targeting pack is missing](../../environments/framework-build.md), record that as a setup gap. Do not change the target just to run the lab.

## Make the test earn its place

In a disposable copy, change the candidate so it attaches a handler on every bind. The owned-once and two-intentional-clicks expectations should fail. Restore the file. Next, imagine caching the first selected ID inside the handler. Counting callbacks alone would miss that defect. The selection check protects against it.

The button subclass raises the event through [Button.OnClick](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.button.onclick?view=netframework-4.8). It does not simulate mouse input, create a visible form or run a desktop message loop. This test cannot establish keyboard behavior, designer compatibility, cross-thread correctness or network retries. For those, follow the [WinForms module](../../environments/winforms.md).

If the assistant has no Windows access, give an approved operator the case names and predicted counts. Record actual counts separately. No log export is necessary.

[Environment directory](../../environments/README.md) · [Lauren Tan’s verification principles](../../environments/lauren-tan.md)
