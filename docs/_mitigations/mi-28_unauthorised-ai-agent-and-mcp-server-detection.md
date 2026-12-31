---
sequence: 28
title: Unauthorized AI Agent and MCP Server Detection
layout: mitigation
doc-status: Draft
type: DET
domain: monitoring
nist-sp-800-53r5_references:
  - cm-8   
  - cm-11 
  - si-4  
  - ca-7  
  - ir-4 
mitigates:
  - ri-26  
  - ri-30  
  - ri-1   
related_mitigations:
  - mi-4   
  - mi-20  
  - mi-23  
  - mi-25  
---

## Purpose

This mitigation provides guidance for discovering and detecting unauthorized AI agents and Model Context Protocol (MCP) servers operating outside approved organizational infrastructure.

MI-20 establishes security governance for MCP servers within the approved boundary. This mitigation addresses components that operate outside that boundary, including locally launched MCP servers that communicate over standard input/output (stdio) and therefore do not traverse a central network proxy.

---

## Key Principles

Effective detection of unauthorized AI agents and MCP servers requires visibility across both endpoint and network environments:

- **Asset Visibility:** Maintain visibility into AI agent installations, configurations and MCP integrations across managed environments.
- **Inventory Verification:** Compare discovered components against approved inventories and deployment policies.
- **Runtime Verification:** Distinguish configured components from components observed executing or communicating.
- **Telemetry Correlation:** Combine endpoint, application and network evidence to improve detection confidence.
- **Risk-Based Response:** Prioritize findings according to available evidence, granted permissions and potential business impact.
- **Data Minimization:** Collect sufficient security metadata without unnecessarily retaining sensitive prompts, credentials or message contents.

---
## Implementation Guidance

### 1. Endpoint Configuration Discovery

Organizations should periodically discover agent and MCP configurations across managed endpoints, including user profiles, application directories and development workspaces.

Relevant information may include:

- Agent or MCP server name.
- Configuration file location.
- Executable or package identity.
- Launch arguments and transport type.
- Remote server destination.
- Associated user and endpoint.

Common locations are listed below. They change between releases, so the list needs regular review.

| Client | User configuration | Project configuration |
|---|---|---|
| Claude Desktop | `claude_desktop_config.json` in the application data folder | None |
| Claude Code | `~/.claude.json` | `.mcp.json` |
| Codex CLI | `~/.codex/config.toml` | `.codex/config.toml` |
| Cursor | `~/.cursor/mcp.json` | `.cursor/mcp.json` |
| Gemini CLI | `~/.gemini/settings.json` | `.gemini/settings.json` |
| VS Code | `mcp.json` in the user profile | `.vscode/mcp.json` |

Project configuration is often stored in source control, so repositories should be searched as well as endpoints.

Where supported, monitor the creation and modification of relevant configuration files. This should include settings that run a command when a project or session opens, such as agent hooks and editor tasks, because malware can use them to start code without the user's approval.

Configuration files can contain access tokens. Discovery tools should record that a credential is present, not its value.

### 2. Runtime Detection

Endpoint monitoring should identify processes associated with AI agents and locally launched MCP servers.

Relevant telemetry includes:

- Process creation and termination events.
- Parent-child process relationships.
- Executable paths and command-line arguments.
- Package identities and versions.
- Associated users and execution environments.

With the stdio transport, the MCP client starts the server as a subprocess, so the parent process is often an agent, editor or desktop application. A shell or package launcher can sit between the two, for example `cmd /c npx` on Windows. Detections should therefore examine the full process tree, not only the direct parent.

Detections should record how strong the evidence is:

| Evidence | What it supports |
|---|---|
| Process whose command line matches a discovered MCP configuration, started under a known MCP client | Direct evidence that the configured server was started. |
| Known agent executable or package running | Direct evidence of the agent. Does not show that MCP is in use. |
| Package or container launcher, such as `npx`, `uvx` or `docker run`, started under a known agent | Supporting evidence of a local MCP server. Agents use the same launchers for other tasks, so check the package or image name. |
| Python or Node.js process with no link to a known agent or configuration | Not sufficient on its own. |

### 3. Inventory Verification

Discovered configurations and runtime activity should be compared against approved inventories.

Approval should not rely solely on a component's display name or executable hash. Deployment context, configuration and package identity should also be considered.

Organizations should distinguish between:

- Approved configurations.
- Approved components observed executing.
- Unregistered configurations.
- Unregistered components observed executing.

Inventory discrepancies should be investigated before being classified as unauthorized activity.

### 4. Network-Based Detection

Network and egress telemetry adds the remote MCP servers and model provider APIs that are being contacted, including from hosts without endpoint monitoring. It does not see local stdio servers, or local HTTP servers that listen on the loopback interface, so Sections 1 and 2 remain the source for those.

Organisations should collect telemetry from:

- The central MCP proxy described in MI-20, where one is in place.
- Egress proxies that inspect TLS.
- DNS, TLS and connection logs at the network boundary and between internal segments, for traffic that does not pass through either proxy.

Detections should record how strong the evidence is:

| Evidence | Visible where | What it supports |
|---|---|---|
| `MCP-Protocol-Version` request header | HTTP headers | Direct evidence of an MCP client. Required on requests after initialisation since specification version 2025-06-18, and on every request in 2026-07-28. |
| `Mcp-Method` request header | HTTP headers | Direct evidence of the operation. Required on every request from specification version 2026-07-28. |
| `Mcp-Name` request header | HTTP headers | Direct evidence of the tool, resource or prompt named. Required on `tools/call`, `resources/read` and `prompts/get` requests from specification version 2026-07-28. |
| `Mcp-Session-Id` request or response header | HTTP headers | Direct evidence of MCP in specification versions 2025-03-26 to 2025-11-25, where the server assigns a session. Removed in 2026-07-28. |
| POST request with an `Accept` header listing both `application/json` and `text/event-stream` | HTTP headers | Supporting evidence. Streamable HTTP requires it, but other streaming APIs can send the same header. |
| TLS server name or DNS query for a known MCP server | Network logs | Indirect evidence. Shows that the host was contacted, not that MCP was used. Not available where Encrypted Client Hello or encrypted DNS is in use. |
| Requests to a model provider API from a host or service account outside the agent inventory | Network logs or HTTP headers | Indirect evidence of an agent. Browsers and approved applications can reach the same hosts. |

Destinations should be compared with the approved inventory:

- Match on host and path where the path is visible, since one host can serve several MCP servers.
- Where the MI-20 tier in use requires a central proxy, treat a direct MCP connection that bypasses it as a finding, even if the server itself is approved.

Network records need the time, source host, destination host and path, response status, MCP headers and inventory result and the approval or exception it was checked against, not message bodies or `Authorization` headers. `Mcp-Name` can contain resource URIs such as file paths, and `Mcp-Param-*` headers carry the tool argument values that a server marks for mirroring, so these should be masked or dropped where they may hold sensitive data. Both can be Base64-encoded, so decode them before matching or masking.

The absence of MCP headers does not show that MCP is not in use. Clients on the older HTTP+SSE transport do not send them, a client can omit them, and they are not visible where TLS is not inspected.

### 5. Monitoring and Response

Organisations should generate alerts when unregistered agent or MCP server configurations are discovered or associated runtime activity is detected.

Alerts should include sufficient information to identify the affected endpoint, user, component and reason for the inventory mismatch.

Findings should be prioritised based on:

- Whether the component is configured or actively running.
- The level of access and permissions associated with the component.
- The sensitivity of affected systems and data.
- The confidence of the available detection evidence.

Security teams should investigate findings against existing approvals and documented exceptions. Compare each observation with the approval or exception in force when it was observed, not when it is reviewed. Keep the observation time and the scope and validity dates of the approval or exception used in triage with the finding, including one that had expired.

For confirmed unauthorized deployments, the response should:

1. Preserve the configuration files, process details and network records before anything is removed.
2. Stop the agent and any MCP servers it started, since child processes can keep running.
3. Remove the configuration and any hooks or startup entries, so that the component does not start again.
4. Revoke and replace credentials that the component could read, in line with MI-23.
5. Establish which systems and data the component accessed, and whether data was sent to an external model provider.
6. Record the outcome, and direct the user to the approval process where there is a valid business need.

---

## Challenges and Considerations

- Configuration discovery does not establish active execution.
- Process creation alone does not establish successful MCP communication or tool execution.
- Incomplete inventories may generate false positives.
- Encrypted network traffic may limit protocol identification.
- Telemetry collection should avoid unnecessary exposure of credentials and sensitive content.
- Configuration paths, package names and executable names change often, so detection content needs an owner and regular review.
- Personal and other unmanaged devices are outside endpoint discovery. Network evidence may be the only source for them.
- Developers may have valid reasons to test new agents. A quick approval route reduces the incentive to hide them.

---

## Importance and Benefits

Detecting unauthorized AI agents and MCP servers provides the following benefits:

- **Shadow AI Visibility:** Shows which agents and MCP servers are in use, not only those that were approved.
- **Assurance for MI-20:** Shows where MCP governance controls are missing or bypassed.
- **Faster Incident Response:** Gives responders the affected user, endpoint, component and destination when a server or package is reported as compromised.
- **Reduced Data Exposure:** Helps identify agents that may send internal data to unapproved model providers.
- **Audit Evidence:** Provides a record of how the approved inventory compares with what is running.

---

## Additional Resources

- [Model Context Protocol Specification](https://modelcontextprotocol.io/specification)
- [MCP Streamable HTTP Transport, version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP Server Configuration in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
