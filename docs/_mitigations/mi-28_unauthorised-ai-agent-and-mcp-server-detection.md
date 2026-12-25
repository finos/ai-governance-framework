---
sequence: 28
title: Unauthorised AI Agent and MCP Server Detection
layout: mitigation
doc-status: Draft
type: DET
domain: monitoring
nist-sp-800-53r5_references:
  - cm-8
  - si-4
  - ca-7
mitigates:
  - ri-26
related_mitigations:
  - mi-4
  - mi-20
  - mi-25
---

## Purpose

This mitigation provides guidance for discovering and detecting unauthorised AI agents and Model Context Protocol (MCP) servers operating outside approved organisational infrastructure.

While MI-20 establishes security governance for MCP servers, organisations also need visibility into agents and servers that operate outside these governance boundaries, including locally launched MCP servers that communicate over standard input/output (stdio) without passing through a central network proxy.

---

## Key Principles

Effective detection of unauthorised AI agents and MCP servers requires visibility across both endpoint and network environments:

- **Asset Visibility:** Maintain visibility into AI agent installations, configurations and MCP integrations across managed environments.
- **Inventory Verification:** Compare discovered components against approved inventories and deployment policies.
- **Runtime Verification:** Distinguish configured components from components observed executing or communicating.
- **Telemetry Correlation:** Combine endpoint, application and network evidence to improve detection confidence.
- **Risk-Based Response:** Prioritise findings according to available evidence, granted permissions and potential business impact.
- **Data Minimisation:** Collect sufficient security metadata without unnecessarily retaining sensitive prompts, credentials or message contents.

---
## Implementation Guidance

### 1. Endpoint Configuration Discovery

Organisations should periodically discover agent and MCP configurations across managed endpoints, including user profiles, application directories and development workspaces.

Relevant information may include:

- Agent or MCP server name.
- Configuration file location.
- Executable or package identity.
- Launch arguments and transport type.
- Remote server destination.
- Associated user and endpoint.

Where supported, monitor the creation and modification of relevant configuration files.

### 2. Runtime Detection

Endpoint monitoring should identify processes associated with AI agents and locally launched MCP servers.

Relevant telemetry includes:

- Process creation and termination events.
- Parent-child process relationships.
- Executable paths and command-line arguments.
- Package identities and versions.
- Associated users and execution environments.

Generic processes such as Python or Node.js should not be classified as AI agents or MCP servers without supporting evidence.

### 3. Inventory Verification

Discovered configurations and runtime activity should be compared against approved inventories.

Approval should not rely solely on a component's display name or executable hash. Deployment context, configuration and package identity should also be considered.

Organisations should distinguish between:

- Approved configurations.
- Approved components observed executing.
- Unregistered configurations.
- Unregistered components observed executing.

Inventory discrepancies should be investigated before being classified as unauthorised activity.

### 4. Network-Based Detection

Network and egress telemetry should complement endpoint monitoring by identifying connections to remote MCP servers outside approved infrastructure.

Detection should distinguish protocol-specific evidence from indirect network indicators, particularly where encrypted traffic limits visibility.

### 5. Monitoring and Response

Organisations should generate alerts when unregistered agent or MCP server configurations are discovered or associated runtime activity is detected.

Alerts should include sufficient information to identify the affected endpoint, user, component and reason for the inventory mismatch.

Findings should be prioritised based on:

- Whether the component is configured or actively running.
- The level of access and permissions associated with the component.
- The sensitivity of affected systems and data.
- The confidence of the available detection evidence.

Security teams should investigate findings against existing approvals and documented exceptions.

Confirmed unauthorised deployments should be handled through established security and governance processes.

## Challenges and Considerations

- Configuration discovery does not establish active execution.
- Process creation alone does not establish successful MCP communication or tool execution.
- Incomplete inventories may generate false positives.
- Encrypted network traffic may limit protocol identification.
- Telemetry collection should avoid unnecessary exposure of credentials and sensitive content.

## Additional Resources

- [Model Context Protocol Specification](https://modelcontextprotocol.io/specification)
- [MCP Server Configuration in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
