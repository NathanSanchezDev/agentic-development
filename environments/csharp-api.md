# Preserve an existing client’s C# API contract

Use when a legacy client depends on a C# HTTP service. A local code improvement can break a client through routing, serialization or an error response even if the business calculation is unchanged.

## Identify the C# API hosting model

| Evidence in the application | Likely starting point | Appropriate next check |
| --- | --- | --- |
| `System.Web.Http.ApiController`, `HttpConfiguration` or `WebApiConfig` | Classic ASP.NET Web API, often Web API 2 | Inspect route registration, message handlers, filters and formatters. Confirm whether IIS, OWIN or another host supplies additional behavior. |
| `Microsoft.AspNetCore`, `ControllerBase` or endpoint mapping | ASP.NET Core | Inspect middleware, endpoint routing and serializer configuration. Use the project’s existing integration host. |
| `ServiceContract`, a .svc endpoint or generated SOAP client | A different boundary, potentially WCF | Stop applying HTTP controller assumptions. Obtain the actual client contract, bindings and service test environment. |

These are clues. Check the startup code, package references and deployed host. A .NET Framework target alone does not identify the server framework.

## Test a legacy client against the HTTP contract

Start from the oldest supported consumer. Read how it constructs the request and handles replies. Use a synthetic record and approved test identities. Establish the expected contract with an owner. Capture behavior that exists today separately from behavior that should be preserved.

| Case | Compare on the base and candidate |
| --- | --- |
| Valid identifier | Method, route, query encoding, status, negotiated content type and parsed values |
| Missing record | Status, error envelope and whether the legacy client distinguishes absent from empty |
| Optional value | Missing field versus explicit null, casing, date and decimal representation |
| Invalid input | Binding and validation outcome, error field names and absence of unintended writes |
| Different accepted formats | Only the JSON, XML or vendor media types the client actually requests |
| Disallowed access | Existing denial contract and absence of private fields, using approved test roles |

**Worked example.** A legacy client treats a missing `discount` property as “use the configured value” and an explicit null as “clear the value.” Both responses can have status 200. A test that deserializes both into a nullable property can erase the difference. Assert property presence on the raw representation and run the real consumer parser against both fixtures. These meanings are fictional and must be established from the actual contract.

## Choose the correct level of proof

1. A direct method test checks the controller’s own decisions after you provide inputs. It cannot exercise every configured route, filter, formatter or proxy.
2. For classic Web API, use an existing test host or an approved in-memory pipeline with the application’s real configuration. Test the relevant request headers and response content. For ASP.NET Core, follow the project’s integration-test conventions. Avoid introducing a new test framework solely for the investigation.
3. For behavior supplied by IIS, Windows authentication, a gateway or a network policy, ask an authorized operator to repeat the case at that boundary. A local identity stub cannot prove that deployment behavior.
4. Compare the same consumer against both revisions. If a response must change, document compatibility, rollout order and recovery before altering the endpoint.

**Prompt for an approved assistant**

> Identify the HTTP stack and the oldest supported caller. Map one request through routing, binding, authorization, application code and response formatting. Draft a compatibility table. Label which cells a controller test can prove and which require the host. Avoid framework or serializer migration.

For sensitive endpoints, return approved result categories and field presence only. Never publish raw customer payloads to illustrate the difference. If the only available evidence is a controller method, report the HTTP contract as pending.

## Technical references

- Microsoft Learn on classic [routing](https://learn.microsoft.com/en-us/aspnet/web-api/overview/web-api-routing-and-actions/routing-in-aspnet-web-api), [message handlers](https://learn.microsoft.com/en-us/aspnet/web-api/overview/advanced/http-message-handlers), [content negotiation](https://learn.microsoft.com/en-us/aspnet/web-api/overview/formats-and-model-binding/content-negotiation) and [unit testing Web API 2](https://learn.microsoft.com/en-us/aspnet/web-api/overview/testing-and-debugging/unit-testing-with-aspnet-web-api).
- [ASP.NET Core integration tests](https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests) cover the other hosting model.
- [Emily Bache’s C# approval test](https://github.com/emilybache/GildedRose-Refactoring-Kata/blob/d6407909c73b2ba61bfa7568af0d9bdce1902fd5/csharp.NUnit/GildedRoseTests/ApprovalTest.cs) illustrates preserved observations in a kata. Review baseline changes independently before accepting them.

[Legacy testing talk](talks.md) · [Tan’s boundary checks](lauren-tan.md)
