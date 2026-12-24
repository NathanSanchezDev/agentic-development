# Trace navigation and event ownership in Prism for WPF

Use when a WPF screen receives the same notification twice, stops refreshing after a tab switch or displays an old selection. This module assumes Prism for WPF. Confirm the package version, container and project conventions before borrowing a namespace or lifecycle hook from a sample.

## Map one user action

A search result opens an order in a detail region. The first visit works. After navigating away and returning, a single selection refreshes the detail twice. Make [a feature map](../skills/ad-verify/references/map.md) before proposing a patch.

| Trace point | Question | Evidence to capture in an approved test run |
| --- | --- | --- |
| Shell and module | Which module registered the destination and for which region? | Region and navigation target, represented by test labels |
| View creation | Did the region reuse the original view or resolve another? | Separate instance labels for view and view model |
| Navigation | What runs on activation and deactivation? | Sequence of navigation callbacks and target decisions |
| Event | How many publishes and deliveries occurred? | One synthetic action ID, publisher count and subscriber instance labels |
| Service | Did a callback issue multiple requests? | Calls at the injected service boundary |
| UI | Did the intended screen display the correct record? | Final visible selection and stale update count |

Trace the actual binding, command and data context. Some projects use direct services or a custom event bus. Do not assume the presence of `IEventAggregator` guarantees that it carried this action.

## Diagnose duplicate Prism event callbacks

1. Exercise A, switch to B, return to A and publish once. Repeat with a new record. Record active and inactive instances without logging customer content.
2. One publish and two callbacks on the same instance suggests repeated registration. Two receiving instances suggest an ownership or lifetime problem. Two publishes and one callback per publish point upstream. One callback with two service attempts points downstream.
3. Inspect `IsNavigationTarget`, `OnNavigatedTo` and `OnNavigatedFrom`. Determine whether the expected subscriber lifetime is the entire instance or only the active visit. A cached view may correctly persist. `KeepAlive` controls region retention. Other references can keep a removed view reachable.
4. Inspect registration, token retention, filtering and unsubscription together. A long-lived subscriber may be intentional. For active-only subscriptions, pair setup and teardown at the same lifetime and verify an inactive view stays silent. Replacing a strong reference with a weak one alone cannot establish this behavior.
5. For background publishing, verify the delivery thread before changing UI-bound state. Prism documents publisher-thread delivery by default and the UI-thread initialization requirement for `ThreadOption.UIThread`. Confirm the behavior against the installed release.

## Test the proposed change

For an active-only contract, require one update per active selection, no update to an inactive instance and a successful later visit. Include a separate subscriber that should legitimately receive the same event. A broad unsubscribe or global suppression can hide the defect and break another module.

**If you cannot launch the shell**, trace source and registration in the approved workspace and return a predicted callback sequence. Ask the Windows operator for instance labels and counts. A mock verifies only the part of the lifecycle the test actually drives. Keep real region reuse and rendering marked unverified.

**Prompt for an approved assistant**

> Trace one selection through the region, view model, subscriptions and service. Identify which object owns each registration. Give two explanations for a duplicate callback and a test that distinguishes them. Do not change the container, lifetime or navigation policy.

## Follow the original material

- Brian Lagunas, [Prism and the Event Aggregator](https://www.youtube.com/watch?v=xTP9_hN_3xA). A framework lesson from 2019. Compare it with your package version.
- Prism Library, [event delivery and subscriptions](https://docs.prismlibrary.com/docs/current/event-aggregator/) and [view and view model participation in navigation](https://docs.prismlibrary.com/docs/current/navigation/regions/view-viewmodel-participation/).
- Prism’s WPF examples at a pinned revision cover [event aggregation](https://github.com/PrismLibrary/Prism-Samples-Wpf/tree/b49c411f9fec13624d71b189c2882bce0f2bd8ac/14-UsingEventAggregator), [reusing views](https://github.com/PrismLibrary/Prism-Samples-Wpf/tree/b49c411f9fec13624d71b189c2882bce0f2bd8ac/20-NavigateToExistingViews) and [region member lifetime](https://github.com/PrismLibrary/Prism-Samples-Wpf/tree/b49c411f9fec13624d71b189c2882bce0f2bd8ac/23-RegionMemberLifetime).

[Tan’s feature mapping practice](lauren-tan.md) · [Restricted access](restricted-access.md)
