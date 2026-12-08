# Agent-Ready Inbound

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24973891.svg)](https://doi.org/10.5281/zenodo.24973891)

Five levels a B2B business can test itself against, to see whether a buyer's AI assistant can find it, get straight answers, ask for a call, and leave a lead that a person still confirms.

Version 1.0, dated 2026-12-08. Author: Sharoze Iftikhar. Published by RevOpsDev.

## Definition

Agent-ready inbound is the practice of making a business findable, answerable and bookable by a buyer's AI assistant, so that the lead it sends can be traced in your CRM and a person confirms anything that commits you.

It covers one path. A buyer at another company asks their own AI assistant about a problem, the assistant finds a B2B business that might solve it, and the buyer wants to talk to that business. Agent-ready inbound covers the business's side of that path.

It is a checklist. It defines no protocol, file format, markup or score. It uses existing specifications, such as MCP servers and WebMCP forms, where they help.

## The five levels

Each level ends in a test question that you answer about your own setup. The passing line says what a pass looks like. Work through the levels in order and stop at the first one you fail.

| Level | Name | Test question | Passing line |
|---|---|---|---|
| 1 | Findable | can an assistant find you and see what you offer? | asked in a fresh chat, an assistant names your services correctly and points to a page or endpoint you control. |
| 2 | Answerable | can it get straight answers from you, not scraped pages? | the questions buyers ask most have short, dated answers that come from you, in a form an assistant can fetch directly. |
| 3 | Bookable | can it check availability and request a call? | an assistant can see free times and send a request for one without the buyer leaving the conversation. |
| 4 | Attributable | does the lead land in your CRM marked as coming from an agent? | you can open the contact record, see that an assistant sent it, and report on those leads separately. |
| 5 | Accountable | does a person confirm anything that commits you? | no meeting, price or promise is final until someone on your side has said yes. |

The full text, with the self-tests, what to build and how each level fails, is in [SPEC.md](SPEC.md).

## Relationship to Enforced Approval

Level 5, Accountable, asks that a person confirms anything that commits the business, and that the confirmation step sits on the business's side rather than in the buyer's assistant. Enforced Approval is a separate draft specification by the same author that states how a server can refuse an agent's write unless an approval exists for that exact change. It is one way to meet Level 5 on a server.

Sharoze Iftikhar. Enforced Approval: Server-side approval of exact agent actions. Zenodo. https://doi.org/10.5281/zenodo.24379987

## How to cite

Sharoze Iftikhar. Agent-Ready Inbound. Version 1.0, 2026. RevOpsDev. Zenodo. https://doi.org/10.5281/zenodo.24973891

That DOI always points to the latest version. Version 1.0 itself is https://doi.org/10.5281/zenodo.24973892.

The DOI is filled in after the first release. See also `CITATION.cff`.

## Links

- Site: https://agentreadyinbound.com
- Framework: https://agentreadyinbound.com/framework/
- Definition and scope: https://agentreadyinbound.com/what-is-agent-ready-inbound/
- Changelog of the site: https://agentreadyinbound.com/changelog/

## Feedback

Open an issue in this repository. Say which level and which part (test question, passing line or note) you mean.

## Licence

The text in this repository is licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). You may share and adapt it if you give credit. The full text is in `LICENSE`.
