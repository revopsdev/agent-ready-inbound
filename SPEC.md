# Agent-Ready Inbound

Version 1.0. Dated 2026-12-08.
Author: Sharoze Iftikhar (ORCID https://orcid.org/0009-0007-6846-939X). Published by RevOpsDev.
Site: https://agentreadyinbound.com
Licence: CC BY 4.0.

## 0. How to read this document

Sections and parts marked **Normative** are the framework. A change to them changes the version number.

Sections and parts marked **Informative** explain, give examples or point to sources. They help you meet a level, but they are not part of the test. They can be updated in a minor release.

This document is a checklist, not a protocol standard. It defines no protocol, file format, markup or score.

## 1. Definition (Normative)

Agent-ready inbound is the practice of making a business findable, answerable and bookable by a buyer's AI assistant, so that the lead it sends can be traced in your CRM and a person confirms anything that commits you.

## 2. Scope (Normative)

### 2.1 What it covers

The term is about one path. A buyer at another company asks their own AI assistant about a problem, the assistant finds a B2B business that might solve it, and the buyer wants to talk to that business. Agent-ready inbound covers the business's side of that path: being found, giving straight answers, accepting a request for a call, recording where the lead came from, and keeping a person in charge of anything that commits the business.

### 2.2 What it does not cover

It is not a web standard. It defines no protocol, file format or markup. It is a checklist, and it uses existing specifications, such as MCP servers and WebMCP forms, where they help.

It is not a scanner or a score. Each level ends in a test question that you answer about your own setup.

It is not about shopping checkout. Agents that buy products for a consumer have their own protocols.

It is not about coding agents, or about the agents a business runs on its own website to chat with visitors. The assistant in question belongs to the buyer.

## 3. How the levels are used (Normative)

There are five levels: Findable, Answerable, Bookable, Attributable and Accountable.

Each level has a **test question** and a **passing line**. The test question is what you ask about your own setup. The passing line is the criterion: a level is passed when the passing line is true of your setup.

The levels build on each other. Work through them in order and stop at the first one you fail.

### 3.1 Who it is for (Informative)

RevOps and marketing operations leads at B2B businesses that sell through a conversation rather than a checkout: consultancies, agencies, and software companies with a sales team. It assumes you have a CRM, a website you can edit, and someone who answers inbound requests. You do not need an MCP server to start, because the first two levels mostly happen on your website.

### 3.2 Why the order matters (Informative)

A server that books calls is no use if no assistant can find it, and a lead you cannot trace is hard to defend in a pipeline review.

## 4. Level 1: Findable

**Test question (Normative):** can an assistant find you and see what you offer?

**Passing line (Normative):** asked in a fresh chat, an assistant names your services correctly and points to a page or endpoint you control.

### 4.1 What it means (Informative)

An assistant asked about your category, or about you by name, can find you and describe what you sell, who it is for, and how to get in touch. If you run an MCP server, the assistant or the buyer can also find its address.

### 4.2 Test yourself (Informative)

1. Open a fresh chat in two assistants with web access. Ask: "What does [your company] offer, who is it for, and how do I talk to them?" Note what is wrong or missing.
2. Ask a category question your buyers would ask, without your name. Note whether you appear at all.
3. Open your robots.txt and check you are not blocking the AI crawlers you want to be read by.
4. View the source of your services page. If the offer only appears after JavaScript runs, some readers will see an empty page.
5. Run your domain through Cloudflare's checker at isitagentready.com [CF-BLOG]. Treat it as a list of conventions to consider, not a score to chase.
6. If you have an MCP server, search for it in the official MCP registry [MCP-REGISTRY] [MCP-REGISTRY-DOCS].

### 4.3 What to build (Informative)

One plain page that states what you offer, for whom, at what price or price range, and how to make contact, in HTML text. If you run a server, publish its URL on your contact page and in your docs, list it in the registry, and serve a server card that names its tools.

An llms.txt file is fine to add, since it takes minutes. Do not rely on it: in a study of 137K sites, Ahrefs found that 97% of llms.txt files received no requests at all [AHREFS-LLMSTXT].

### 4.4 How it fails (Informative)

- The offer lives in a PDF, a slide deck or a page built entirely in JavaScript.
- The server exists, but nothing on the main site links to it.
- The site describes outcomes in general terms and never says what you actually do.

## 5. Level 2: Answerable

**Test question (Normative):** can it get straight answers from you, not scraped pages?

**Passing line (Normative):** the questions buyers ask most have short, dated answers that come from you, in a form an assistant can fetch directly.

### 5.1 What it means (Informative)

When an assistant needs a fact from you (price, fit, limits, timelines, how you work), it can get your own answer, short and dated, instead of guessing from scraped marketing copy or a third-party review.

### 5.2 Test yourself (Informative)

1. Write down the five questions buyers ask most before a first call.
2. For each one, find the sentence on your site that answers it. If there is none, or it takes a paragraph to get there, that question fails.
3. Ask an assistant the same five questions about you and compare its answers with yours.
4. Check the date on each answer. If you cannot tell when it was last true, neither can the assistant.

### 5.3 What to build (Informative)

Start with a page of direct answers on your site. If you run a server, add read-only tools that return reviewed answers, each with the date it was last checked and its source, and that return nothing rather than a guess when no answer matches.

### 5.4 How it fails (Informative)

- Pricing sits behind "contact us", so assistants fill the gap from whatever else they find.
- Answers exist but are years old, with no date to show it.
- A server returns marketing copy instead of answers, or makes up an answer when it has none.

## 6. Level 3: Bookable

**Test question (Normative):** can it check availability and request a call?

**Passing line (Normative):** an assistant can see free times and send a request for one without the buyer leaving the conversation.

### 6.1 What it means (Informative)

An assistant can check when you are free and send a request for a call, with the buyer's consent, without the buyer leaving the conversation to hunt for a form.

### 6.2 Test yourself (Informative)

1. Ask an assistant: "When can I get a 30-minute call with [your company] next week?" Note whether it can answer at all.
2. Open your booking page with JavaScript turned off. If nothing shows, a reader that does not run scripts sees nothing either.
3. Count the steps from your homepage to a requested call. Each step is a place to lose the buyer.

### 6.3 What to build (Informative)

Two tools: one that returns free windows only (never event titles or attendees), and one that takes the buyer's details and one to three proposed times and sends a request. Add rate limits. Treat the request as a request, and confirm it yourself (see Level 5, Accountable).

A page's own forms can also be exposed to agents that work inside the buyer's browser, with WebMCP. You add a tool name, a tool description and a description for each field to an ordinary HTML form, and the browser turns it into a tool the agent can fill in [CHROME-WEBMCP]. In Chrome it is an early preview that needs a flag or an origin trial, and the WebMCP draft [WEBMCP-DRAFT] is not a W3C standard, so treat it as an experiment. Browsers without it ignore the extra attributes and the form works as before. The request a call page on agentreadyinbound.com (https://agentreadyinbound.com/request-a-call/) is a live case.

### 6.4 How it fails (Informative)

- The availability tool leaks meeting titles or other people's names.
- Requests are booked straight into the calendar with nobody checking them.
- No rate limit, so one runaway client fills a week with requests.

## 7. Level 4: Attributable

**Test question (Normative):** does the lead land in your CRM marked as coming from an agent?

**Passing line (Normative):** you can open the contact record, see that an assistant sent it, and report on those leads separately.

### 7.1 What it means (Informative)

A lead that came through an assistant arrives in your CRM marked that way, so you can count those leads, follow them through the pipeline and decide whether the work at levels one to three is paying off.

### 7.2 Test yourself (Informative)

1. Send yourself a test request through the agent path (your server, or an assistant filling your form).
2. Find the contact in your CRM. Look at the source fields and the form submission.
3. Ask: could someone who did not send it tell this lead came from an assistant? Could you build a report of all such leads?

### 7.3 What to build (Informative)

A field on the request that names the assistant or client that sent it, carried into a contact property you can report on. A separate form or source value for agent requests keeps them apart from ordinary form fills. On the server side, log which client software connected and which tool was called, without logging arguments or message content.

### 7.4 How it fails (Informative)

- Agent leads arrive with the same source as every other form fill, or with an unknown source.
- The assistant name is captured but never mapped to a property, so nobody can report on it.
- The server logs full arguments, which turns a usage log into a store of personal data.

## 8. Level 5: Accountable

**Test question (Normative):** does a person confirm anything that commits you?

**Passing line (Normative):** no meeting, price or promise is final until someone on your side has said yes.

### 8.1 What it means (Informative)

Anything that commits your business (a meeting, a price, a discount, a promise of delivery) is confirmed by a person before it counts. The assistant can ask; it cannot agree on your behalf.

### 8.2 Test yourself (Informative)

1. List every action an assistant can trigger through your site or server.
2. For each, write down who confirms it, and how the buyer learns it is confirmed.
3. Mark any action that relies on the buyer's assistant asking its user first. That check belongs to someone else's software, so you cannot rely on it.

### 8.3 What to build (Informative)

Make every committing action a request that a person approves, and tell the buyer so in the tool's response. Keep the confirmation step on your side, on the server or in your own process, rather than in the assistant's prompt. Keep a log of what was requested and when.

For a fuller treatment of this level, see Enforced Approval [ENFORCED-APPROVAL], an open draft by the same author on server-side approval of exact agent actions.

### 8.4 How it fails (Informative)

- An assistant can book, quote or discount directly, and the first person to see it is the buyer.
- The only safeguard is the assistant asking "are you sure?", which you do not control.
- There is no record of who requested what, so a dispute comes down to memory.

## 9. The limit to plan around (Informative)

As of December 2026, assistants do not connect to a vendor's MCP server on their own. OpenAI's published documentation for ChatGPT says the buyer has to add the server's URL themselves [OPENAI-MCP]. An assistant can read your website and mention that you have a server, but it will not attach the server and start calling your tools mid-conversation.

Two things follow. Make the endpoint easy to find: put the URL on your contact page and in your documentation, and list it in the official MCP registry. Then say in one sentence what connecting gives the buyer, for example "reviewed answers with dates and sources, and a way to ask for a call". Nobody adds a vendor's connector without a reason.

In practice, Findable and Answerable mostly happen on your website, which any assistant with web access can read. Bookable and Attributable mostly happen on a server that only some buyers will connect. Plan for both.

## 10. References (Informative)

Each source was checked on the date given.

- [AHREFS-LLMSTXT] Ahrefs, 15 June 2026. https://ahrefs.com/blog/llmstxt-study/ (checked 2026-12-05)
- [CF-BLOG] Cloudflare blog, 17 April 2026. https://blog.cloudflare.com/agent-readiness/ (checked 2026-12-05). Checker: https://isitagentready.com/
- [CHROME-WEBMCP] Chrome for Developers, WebMCP guide. https://developer.chrome.com/docs/modern-web-guidance/guides/webmcp/webmcp (checked 2026-12-05)
- [ENFORCED-APPROVAL] Sharoze Iftikhar. Enforced Approval: Server-side approval of exact agent actions. Zenodo. https://doi.org/10.5281/zenodo.24379987. Site: https://enforcedapproval.org (checked 2026-12-05)
- [MCP-REGISTRY] Official MCP registry. https://registry.modelcontextprotocol.io/ (checked 2026-12-05)
- [MCP-REGISTRY-DOCS] MCP registry documentation. https://modelcontextprotocol.io/registry/about (checked 2026-12-05)
- [OPENAI-MCP] OpenAI Help Centre, connecting custom MCP servers in ChatGPT. https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt (checked 2026-12-05)
- [WEBMCP-DRAFT] WebMCP draft. https://webmachinelearning.github.io/webmcp/ (checked 2026-12-05)
