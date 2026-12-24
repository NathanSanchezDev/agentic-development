# Reproduce a classic .NET Framework build

Use when a C# project works in a long-lived Visual Studio installation but fails on a new machine or isolated worker. The first deliverable is an explanation of the baseline. Keep upgrades separate from maintenance unless the task explicitly includes both.

## Record what the build depends on

| Inspect | Record | Failure it helps explain |
| --- | --- | --- |
| Solution and project files | Project type, target framework, compiler language version, configuration and platform mapping | A modern language feature or dependency fails in the original build |
| MSBuild and imported targets | Approved build entry point, required workloads and custom build steps | A project loads in one Visual Studio installation only |
| Reference assemblies | Targeting pack matching the project | MSB3644 or a build that targets a different framework |
| Package resolution | `packages.config` or `PackageReference`, approved sources, restored versions and local cache assumptions | A warm machine builds while clean restore fails |
| Runtime dependencies | CPU architecture, COM/native libraries, vendor controls and binding redirects | Build passes but a form or API fails at startup |

Check repository scripts and the last successful build configuration before suggesting a command. Do not print feed credentials, license files or connection strings. Project builds can execute custom targets. Run trusted projects only in the authorized environment.

## Diagnose MSB3644 before changing the target

An agent proposes changing `TargetFrameworkVersion` after MSB3644. First compare the requested version and installed reference assemblies. Check for a mistyped target and ask the build owner whether the approved targeting pack is present. An installed runtime alone cannot establish that its reference assemblies are available. Retargeting may change behavior and deployment requirements.

For private dependencies, identify which source provides the exact approved package version. A failed restore establishes a missing prerequisite. Keep that separate from a failing assertion. On managed machines use the organization’s approved Visual Studio layout and package sources. Do not add a public feed or change global package configuration to make a test green.

## Prove the baseline

1. On a permitted clean worker, record revision, build command, toolchain, platform and test identity. Use the same setup for the base and candidate.
2. Confirm the untouched base can build and run one known-good check. If it fails, classify environment, missing access or application failure. Record the first actionable error.
3. Run the smallest feature-specific reproduction and a neighboring case. Record the exact artifact under test. A successful solution build does not demonstrate runtime behavior.
4. Repeat from a second clean workspace. When an undocumented prerequisite explains the difference, add a targeted preflight to the project’s supported build path.

The [WinForms lab](../examples/winforms-events/README.md) is a small non-SDK project targeting .NET Framework 4.8. It uses no third-party packages. Building it cannot establish that a larger private solution has all its dependencies.

## Technical references

- [MSBuild diagnostic MSB3644](https://learn.microsoft.com/en-us/visualstudio/msbuild/errors/msb3644) and [.NET reference assemblies](https://learn.microsoft.com/en-us/dotnet/standard/assembly/reference-assemblies)
- [NuGet local feeds](https://learn.microsoft.com/en-us/nuget/hosting-packages/local-feeds) and [package restore](https://learn.microsoft.com/en-us/nuget/consume-packages/package-restore)
- [Visual Studio offline installation](https://learn.microsoft.com/en-us/visualstudio/install/create-an-offline-installation-of-visual-studio)

[Environment directory](README.md) · [Tan’s local-first verification](lauren-tan.md)
