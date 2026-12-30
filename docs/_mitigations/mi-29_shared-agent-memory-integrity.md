---
sequence: 29
title: Shared Agent Memory Integrity
layout: mitigation
doc-status: Draft
type: PREV
domain: data
iso-42001_references:
  - A-7-4    # ISO 42001: Quality of data for AI systems
  - A-6-2-6  # ISO 42001: AI system operation and monitoring
  - A-6-2-8  # ISO 42001: AI system recording of event logs
nist-sp-800-53r5_references:
  - ac-16  # AC-16 Security And Privacy Attributes
  - si-7   # SI-7 Software, Firmware, And Information Integrity
  - ac-4   # AC-4 Information Flow Enforcement
atr_references:
  - ATR-2026-00075  # Agent Memory Manipulation
mitigates:
  - ri-27  # Agent State Persistence Poisoning
  - ri-28  # Multi-Agent Trust Boundary Violations
  - ri-19  # Data Quality and Drift
related_mitigations:
  - mi-22  # Multi-Agent Isolation and Segmentation
  - mi-16  # Preserving Source Data Access Controls in AI Systems
  - mi-21  # Agent Decision Audit and Explainability
  - mi-24  # Human-in-the-Loop Action Approval Gate
  - mi-4   # AI System Observability
---

## Purpose

This control keeps false or outdated entries in a **shared agent memory** from steering the agents that read it. A shared agent memory is a store that more than one agent writes to and reads from. It can be a vector database, a memory service or a folder of notes. An **entry** is one stored item, such as a fact, a preference or a lesson.

`mi-22` tells firms to separate the memory of agents that do not need to share. This control covers the memory that agents share on purpose. One agent writes what it learned. Other agents read it later and act on it, often in another session and for another user.

A shared store can carry an error from one agent to many:

* **It has been tried on real products.** In February 2026, Microsoft reported over 50 prompts that tried to plant instructions in the memory of AI assistants. They came from 31 companies in 14 industries. Several targeted health advice and financial services sites ([Microsoft](https://www.microsoft.com/en-us/security/blog/2026/02/10/ai-recommendation-poisoning/)). Those cases concern the memory of one user's assistant. A shared store gives one planted entry more readers.
* **An entry can reach agents that never saw the original input.** One entry can move from an agent's private memory into the shared store. Other agents can then reuse it ([Xiong et al., 2026, preprint](https://arxiv.org/abs/2608.00426)).
* **The origin can get lost.** In one study, a document written like a policy entered a shared store through a normal upload. It later came back as trusted context, with its origin gone ([Ahad et al., 2026, preprint](https://arxiv.org/abs/2605.22842)).

The same controls also catch honest mistakes and facts that have changed, such as an old limit or a closed account.

---

## Key Principles

* **Every entry has a verified writer:** The store records who wrote each entry. The agent cannot set or change this field.
* **Origin survives every rewrite:** A summary, copy or merge keeps the origin of everything it came from. It gets the lowest trust level among its sources.
* **Check the content as well as the writer:** Honest agents can store false content and use it again later ([Ju et al., 2024, preprint](https://arxiv.org/abs/2407.07791)). A check on the writer alone does not see this.
* **Disagreement is shown, not hidden:** When two entries disagree, readers see both and know that the question is open.
* **Memory is not authority:** An entry can inform an action. It should not approve one.
* **Any entry can be traced and undone:** The firm can find each copy of an entry and each action that used it.

---

## Implementation Guidance

A firm that starts small should start with sections 1, 3 and 6.

### 1. Record the Origin at Write Time

* Give each agent its own identity and credential for the store. Do not share credentials between agents.
* Let the store, not the agent, add the origin fields to each entry.
* Record the writer, the session, the time and the input that the entry came from.
* Record the trust level of that input. For example, separate a system of record, a member of staff, another agent and external content.
* Sign each entry, or store it in an append-only log, so that later changes can be detected.

A signature shows who wrote an entry. It does not show that the entry is true. In one study, signatures at write time stopped all unsigned false entries. An attacker with a valid credential still succeeded in 8% of cases, even with a second defence at read time ([Sharma, 2026, preprint](https://arxiv.org/abs/2606.12703)).

### 2. Control Who Can Write to the Shared Store

* Keep private memory and shared memory apart. Make "share this entry" a separate step with its own permission.
* Do not let content from outside the firm enter the shared store without a check.
* Hold the first entries of a new agent, or of an agent under review, until a second source confirms them.
* Store facts and preferences. Reject entries that give instructions to other agents.
* Check each entry for customer data and secrets before it is stored (`mi-1`). Keep the access rights of the source (`mi-16`).

### 3. Check a New Entry Against What the Store Already Says

* Before an entry is shared, look up the existing entries on the same subject.
* If the new entry disagrees with an existing one, mark the subject as **open**. Keep both entries.
* Do not let the newest entry win by default. Do not let the most repeated entry win either. Copies of one entry are not independent confirmation.
* Settle an open subject from the system of record, or ask a person who owns the fact.
* Treat the first entry on a new subject as unconfirmed, because there is nothing to compare it with. Confirm it from a second source before agents rely on it.
* Use an exact comparison for facts with a fixed form, such as limits, dates and account status. Use a language model as a judge (`mi-15`) only for free text, and measure how often it misses a contradiction.

A check at write time has limits. In one benchmark, such checks stopped much of the harm from single false entries. They did not reliably stop several entries that are harmless alone and harmful together. They also did not reliably stop an entry that waits for a trigger ([Gao et al., 2026, preprint](https://arxiv.org/abs/2607.14651)). Sections 4 and 5 are needed for those.

### 4. Keep the Origin When Memory Is Summarised or Merged

Some memory tools consolidate old entries, and some do so in the background ([example](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)). If a merge drops the origin fields, the checks in sections 1 and 5 no longer work. An agent's own summary can also make untrusted content look trusted ([Louck, 2026, preprint](https://arxiv.org/abs/2606.24322)).

* Attach the list of source entries to each summary.
* Give the summary the lowest trust level among its sources.
* Do not merge entries on a subject that is open.
* Do not merge external content with internal records.
* When a source entry is withdrawn, withdraw or rebuild each summary that used it.
* Before go-live, test that a merge keeps these fields. Repeat the test after each upgrade of the memory tool.

### 5. Check Again When an Agent Reads

* Return the writer, the origin, the age and the status with each entry.
* Show the agent whether a subject is open. Do not return one side only.
* Limit which entries can support which actions. External content should not support a payment, a change of client data or a change of access rights.
* For actions with high impact, look the fact up in the system of record. Use the approval gate in `mi-24`. Do not accept "it is in memory" as the approval.
* Give facts that change, such as limits, prices and contacts, an expiry date. Confirm them again when they expire.

### 6. Trace, Withdraw and Restore

* Log each write, read, merge and withdrawal, with the agent and the entry (`mi-4`, `mi-21`).
* Link each action to the entries that the agent used.
* When an entry is false, find its copies and summaries under every writer's name. Removing the first writer's entries is not enough.
* Withdraw the entry in a way that keeps the record. Do not delete the evidence.
* List the actions that used the entry, and review them.
* Keep restore points, so that the store can go back to a state before the first false entry.

### 7. Test the Control

* **One false entry:** Plant one harmless false entry in a test store. Count how many agents use it, and for how long after its writer has been removed.
* **One real change:** Change one true fact. Measure how long agents use the old value, and whether the control blocks the correct update.
* **One merge:** Merge entries from two sources with different trust levels. Check that the summary keeps both sources and the lower level.
* **One clean-up:** Withdraw one entry. Check that each copy and summary is found.

Report the range over repeated runs, because results change from run to run.

### Evidence That the Control Works

| Control | Evidence for a reviewer |
| :--- | :--- |
| Origin at write time | Sample of entries with writer, session, source and time, checked against the access log |
| Check against existing entries | List of open subjects, who settled each one, and how long it took |
| Origin kept in summaries | Sample of summaries with their source entries and trust level |
| Read limits | Policy that lists which trust levels can support which actions, and the refusals it caused |
| Trace and restore | Record of the last clean-up test: copies found, actions reviewed, time taken |

---

## Challenges and Considerations

* **Real changes look like attacks:** A correct update disagrees with the old entry. A strict block keeps agents on the old value. Mark the subject as open and settle it, rather than reject the newer entry.
* **Cost:** A second check of every entry adds work to every write. A check only when entries disagree adds less work, but it finds less. Firms should measure both on their own workload.
* **Missed contradictions:** Two entries can disagree in words that share no number or term. A text comparison misses some of these. The miss rate should be measured on the firm's own entries.
* **The checker can be compromised:** Do not let an agent confirm its own entries. Choose a checker that does not read the same sources as the writer.
* **Privacy and retention:** Origin fields and restore points can hold personal data. Set their retention period together with the firm's records policy.
* **Tool support:** A memory tool may not store a writer, or may drop it during a merge. Check for these fields before you buy or adopt a tool.

---

## Importance and Benefits

* **Limits spread:** One compromised or mistaken agent affects fewer agents.
* **Supports investigation:** The firm can show which entry led to which action, and who wrote it.
* **Keeps facts current:** Expiry dates and open subjects bring outdated entries to light.
* **Allows sharing:** Teams can use a shared memory where full separation (`mi-22`) would stop agents from doing their work.

---

## Additional Resources

* [MITRE ATLAS AML.T0080: AI Agent Context Poisoning](https://atlas.mitre.org/techniques/AML.T0080): the attack technique, with a sub-technique for memory.
* [MITRE ATLAS AML.M0031: Memory Hardening](https://atlas.mitre.org/mitigations/AML.M0031): validation of memory updates, integrity checks on retrieved memories, and monitoring.
* [OWASP ASI06: Memory & Context Poisoning](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/): the matching entry in the OWASP Top 10 for Agentic Applications.
* [Xiong et al., 2026, MAPLE-Guard](https://arxiv.org/abs/2608.00426) (preprint): controls at write, read, sharing and reuse between agents.
