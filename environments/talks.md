# Talks and documentation for legacy development

Choose a recording by the decision you need to make. Dates refer to YouTube publication. The descriptions and jump links below use the publishers’ descriptions and chapter markers. The exercises are our own. Some sources teach framework mechanics or testing techniques that predate current agents.

## If you watch only one

**Marcel de Vries · [Opening Up Your App to AI Agents](https://www.youtube.com/watch?v=BjDHXmC8mWY)**

Published by the .NET channel on December 22, 2026, from Live! 360 Orlando. The talk connects an existing desktop application to agent tools. For a maintenance team, the useful question is which existing operation an agent could safely observe before considering a broader integration.

| Jump | Topic from the published chapters | Question for your team |
| --- | --- | --- |
| [03:50](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=230s) | Existing Windows Forms application | Which behavior must remain stable? |
| [14:59](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=899s) | Building C# endpoints | Can one domain operation answer a recurring support question? |
| [17:35](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=1055s) | .NET Framework 4.8 demonstration | Which parts have to stay on the Windows machine? |
| [25:21](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=1521s) | Choosing endpoint boundaries | Can the operation return only the evidence the caller needs? |
| [30:11](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=1811s) | Caller identity and permissions | Who may see which project, run and result? |
| [34:04](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=2044s) | Domain boundaries | Which service owns the decision? |
| [36:59](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=2219s) | Refactoring with .NET 10 | Which improvement can we verify without a runtime upgrade? |
| [41:44](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=2504s) | Combining tools and skills | Which steps need judgment and which belong in code? |

Try the [internal tool design](internal-tools.md). If MCP is unavailable, complete the identical evidence request using an operator.

## Five complementary recordings

| Recording | Start here | Apply it |
| --- | --- | --- |
| [GitLab’s self-hosted AI walkthrough](https://www.youtube.com/watch?v=u5PRHXkg16I), July 28, 2025 | [00:16 architecture](https://www.youtube.com/watch?v=u5PRHXkg16I&t=16s), [05:14 explanation demo](https://www.youtube.com/watch?v=u5PRHXkg16I&t=314s) | Inventory where inference, tools and artifacts would live. Compare the video with the current [offline deployment requirements](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/offline_deployment/). |
| [.NET on modern WinForms development](https://www.youtube.com/watch?v=HxFpqe7HHpU), August 20, 2026 | Contrast the existing business application with the new application described by the publisher. | Mark every suggestion that depends on a newer framework. Compare the [published WinForms skill](https://github.com/dotnet/skills/blob/33c0c744b09ba5c8c0f73b0ec12cbedbc8806412/plugins/dotnet-winforms/skills/winforms-expert/SKILL.md) with your designer. |
| [Brian Lagunas on Prism events](https://www.youtube.com/watch?v=xTP9_hN_3xA), January 11, 2019 | Follow the publisher and subscriber in the example. | Draw the same path for a current [Prism WPF feature](prism-wpf.md). Validate lifetime and thread assumptions for your version. |
| [Emily Bache on testing legacy code](https://www.youtube.com/watch?v=cKj5cz8uAOM), May 15, 2024 | [07:19 Gilded Rose](https://www.youtube.com/watch?v=cKj5cz8uAOM&t=439s), [30:32 combination approvals](https://www.youtube.com/watch?v=cKj5cz8uAOM&t=1832s) | Use [her C# kata](https://github.com/emilybache/GildedRose-Refactoring-Kata/tree/d6407909c73b2ba61bfa7568af0d9bdce1902fd5/csharp.NUnit) to choose cases before asking for a refactor. Have the owner review unexpected behavior before freezing a baseline. |
| [Krystal Folkes on modernizing a legacy .NET app](https://www.youtube.com/watch?v=Pfup4av4Qgk), May 21, 2026 | [01:32 legacy dependencies](https://www.youtube.com/watch?v=Pfup4av4Qgk&t=92s), [04:30 assessment](https://www.youtube.com/watch?v=Pfup4av4Qgk&t=270s), [05:13 migration planning](https://www.youtube.com/watch?v=Pfup4av4Qgk&t=313s) | The example uses ASP.NET Web Forms. Borrow the dependency assessment. Windows Forms and Web API 2 require separate runtime checks. |

## Carry one lesson back to work

Pick one constraint from the [environment directory](README.md). Pair it with [one practice from Lauren Tan](lauren-tan.md). Write down the allowed evidence, the predicted failure and a neighboring success. Decide whether the result justifies a change to a test, tool, instruction or review procedure.

For official migration guidance, see Microsoft Learn’s [WPF assessment and upgrade walkthrough](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/migration/how-to-upgrade-wpf). The maintenance modules work without an upgrade or a specific coding assistant.
