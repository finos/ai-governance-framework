---
sequence: 26
title: Agent External Action Inventory and Regulatory Trigger Mapping
layout: mitigation
doc-status: Draft
type: PREV
domain: oversight
mitigates:
  - ri-22
  - ri-24
  - ri-25
  - ri-26
related_mitigations:
  - mi-18
  - mi-21
  - mi-24
eu-ai-act_references:
  - annex-3  # Annex III: High-Risk AI Systems Referred to in Article 6(2)
  - c3-s3-a25  # III.S3.A25: Responsibilities Along the AI Value Chain
  - c4-a50  # IV.A50 Transparency Obligations for Providers and Deployers of Certain AI Systems
---

### Purpose

AI agents plan, call external tools, and carry out multi-step tasks with
limited human involvement. Each tool an agent can call reaches into the
world in some way: it reads data, writes records, sends messages, moves
money, publishes content, etc. Every one of those actions can bring a different
set of legal obligations with it.

This mitigation asks providers and deployers to write all of that down.
Build a complete inventory of what the agent can do, then map each action
to the regulatory requirements it triggers. Classification, risk
management, and oversight all depend on that picture being complete. An
action missing from the inventory is an obligation nobody has planned for.

The approach draws on Nannini et al., "AI Agents Under EU Law"
(arXiv:2604.04604), which makes the case for the inventory as the starting
point for agent compliance under EU law.

### Key Principles

1. **Start with the inventory.** Work out what the agent can actually do,
   then classify it. A risk classification made while parts of the tool
   catalogue are still unmapped rests on guesswork.
2. **Cover the whole tool catalogue.** Include the rarely used tools and
   the ones that only run as part of a chain. Agents combine tools in ways
   that are hard to predict: with k tools and n steps, the possible
   execution paths grow toward k^n. Any tool left off the inventory is a
   surface nobody has assessed.
3. **Enforce permissions outside the model.** Instructions in a system
   prompt guide behaviour, and they give you nothing to audit and nothing
   to enforce. Give each inventoried action an explicit authorization
   scope and enforce it where the action happens, at the API and
   credential layer, with least-privilege access and short-lived
   credentials.
4. **Set the automation boundary action by action.** Decide for each
   action whether it can run on its own, needs a person to confirm it, or
   cannot be undone once taken. Deployers need to be able to adjust those
   settings for their own context. A blanket rule covering every financial
   action, say, will be wrong in both directions somewhere.
5. **Keep the inventory current.** Agents change after deployment. Memory
   accumulates, new tools get connected, behaviour shifts with feedback.
   Version the inventory, compare it against what the agent actually does,
   and update the regulatory map whenever the picture changes.

### Implementation Guidance

**Build the inventory.** For every tool in the agent's catalogue, record:

| Field | What to capture |
|---|---|
| External action | The state-changing action the tool performs (send, write, transact, publish, delete) |
| Data flows | Personal data processed, generated, or retrieved, including interaction data that may feed back into behaviour |
| Connected systems | Every external system, API, database, and MCP server the tool reaches |
| Affected persons | Everyone whose rights the action can affect, including people beyond the direct user, such as email recipients, customers, and anyone whose records change |
| Authority level | Whether the action runs on its own, needs human confirmation, or cannot be undone |
| Regulatory triggers | The legislation each action activates (see the trace below) |

**Trace each tool through four questions.** Putting the answers together provides the regulatory map:

1. Does this tool process personal data? GDPR applies.
2. Does it connect to a connected product or a related service? The Data
   Act applies.
3. Does it publish or moderate content on a platform? The Digital Services
   Act applies.
4. Does it operate in a regulated sector? Sector rules apply, such as
   MiFID II in finance, MDR for medical devices, or NIS2 for essential
   services.

**Use the deployment category as a starting template.** Agent deployments
tend to fall into familiar patterns: customer service, HR and recruitment,
coding and DevOps, finance and accounting, sales and marketing, research,
IT operations, healthcare, personal assistance. Pick the pattern closest
to your deployment to see which obligations to expect, then trace your
actual tools to confirm which ones apply. A recruitment agent and a
research agent may run on similar machinery, and their obligations look
very different.

**Watch for drift.** Save versioned snapshots of the inventory at regular
intervals: the tool catalogue, memory state, and policy settings. Compare
observed behaviour against the baseline from your conformity assessment.
When drift passes the thresholds you have set, reassess. Part of that
reassessment is checking whether the change counts as a substantial
modification under Article 3(23) of the EU AI Act. A new tool, a new data
source, or a new group of affected people all change the inventory, and
the regulatory map changes with it.

**Scope.** This mitigation covers the inventory and the mapping. Building
out a full compliance programme around it, and any changes to how use
cases are categorised, are separate pieces of work that can follow from
it.

