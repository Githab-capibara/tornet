# 05. Model Routing Todo

- **Authors:** @Githab-capibara
- **Date:** 2026-10-10
- **Project:** tornet v2.0.2 — Extended with Multi-Provider Model Routing & Research Pipeline
- **Status:** In Progress

## Core Architecture Requirements

### 1. Model Routing System (OpenCode + HNC Fallback)
- [ ] **Level 1 (OpenCode — Primary):**
  - Provider: OpenCode
  - Model: `openzen/big-pickle`
  - Base URL: `http://localhost:3000/v1`
  - API Key: `sk-REDACTED` (see local secrets, never commit)
  - Proxy Location: `/home/d/my/FreeQwenApi`
  - **Rate Limit Behavior:** On 429 — start a timer until the limit resets
  - **Fallback Policy:** Ignore unless it is 429
- [ ] **Level 2 (HNC — Backup):**
  - Provider: HNC
  - Model: `hnc/auto`
  - **Activation:** After the OpenCode timer expires (on 429)
  - **Request Policy:** Keep sending requests while Level 1 limits are reset
  - **Retry Policy:** Never stop, even on errors

### 2. Routing Logic
- [ ] **Priority:** OpenCode is always priority #1
- [ ] **Fallback:** HNC activates only after the OpenCode timer
- [ ] **Timer Safety Margin:** Timer must refresh 1 minute BEFORE the limit (if the limit is in 5 hours — timer set to 5h 1m)
- [ ] **No Other Providers:** Only these 2 providers, no other chains

### 3. FreeQwenApi Integration
- [ ] **Project Location:** `/home/d/my/FreeQwenApi`
- [ ] **Base URL:** `http://localhost:3000/v1` (or the real one from the project)
- [ ] **Authorization:** `sk-REDACTED` (see local secrets, never commit)
- [ ] **Purpose:** Local OpenAI-compatible proxy to Qwen Chat
- [ ] **Key Modules:**
  - `src/browser/browser.js` — Stealth Chromium
  - `src/browser/proxyManager.js` — Proxy rotation
  - `src/api/routes.js` — HTTP routes
  - `src/api/chat.js` — Core chat logic
  - `src/api/toolParser.js` — Tool-call parser
  - `src/api/tokenManager.js` — Multi-account manager

### 4. Rate Limiting & Retry Logic
- [ ] **429 Detection:** Handle HTTP 429
- [ ] **Rate Limit Timer:** Start the timer on 429
- [ ] **Retry While Limited:** Keep going through HNC until the limit resets
- [ ] **Switch Back:** When the limit resets, return to OpenCode by priority
- [ ] **Safety Buffer:** Timer = limit_reset_time + 1 minute

### 5. Context Compression & Transfer
- [ ] **Context Storage:** .md files to pass context between phases
- [ ] **Compression:** Compress context between phases
- [ ] **Pass-through:** Context must flow from phase to phase

## Research Pipeline Phases

### Phase 0 — Workflow Setup
- [ ] **Orchestration Agent:** Only launches sub-agents, does nothing itself
- [ ] **Sub-agent Tools:** Special tools inside the sandbox
- [ ] **Context Setup:** Prepare the context files
- [ ] **Tool Configuration:** Limit 5 requests/sec for all tools
- [ ] **Sandbox Setup:** Special sandbox with tools

### Phase 1 — Data Collection (Recon)
- [ ] **Surface Attack Recon:** Surface-level reconnaissance
- [ ] **Orchestration Control:** The orchestrator launches sub-agents
- [ ] **Tool Usage:** Sub-agents use the special tools in the sandbox
- [ ] **Scope Definition:** Define the attack surface
- [ ] **No Actions:** Data collection only, no changes

### Phase 2 — Vulnerability Scanning
- [ ] **Vulnerability Scanning:** Active search for vulnerabilities
- [ ] **Sub-agent Division:** Different sub-agents for different areas
- [ ] **Tool Intensive:** Heavy tool usage
- [ ] **Domain Coverage:** All areas of the site/service

### Phase 3 — Vulnerability Filtering
- [ ] **Severity Assessment:** Rate criticality
- [ ] **Mid/Hig Requirement:** At least 1 MID + 1 HIG to advance
- [ ] **Failback Logic:** If < 1 MID + 1 HIG — roll back to Phase 2
- [ ] **Price Reduction:** The sub-agent must lower the severity estimate
- [ ] **Retry or Failback:** Decide: retry or roll back

### Phase 5.1 — Attack Chain Building
- [ ] **Attack Chain Building:** Build a chain from the found vulnerabilities
- [ ] **Success Path:** If the chain is built → go to Phase 6.1
- [ ] **Fail Path:** If no chain → go to Phase 5.2

### Phase 5.2 — Virtual Chat (Separate Orchestrator)
- [ ] **Separate Orchestration:** A new orchestrator agent in its own sandbox
- [ ] **Repeat Phases 0-3:** Repeat phases 0-3 to build the attack
- [ ] **Attack Simulation:** Build the full vulnerability chain → attack
- [ ] **Context Isolation:** Context separate from the main attack

### Phase 6 — Evidence and Demonstration

#### Phase 6.1 — Findings
- [ ] **Chain Writeup:** Writeup for the attack chain
- [ ] **Vuln Writeups:** One writeup per vulnerability in the chain
- [ ] **Template Compliance:** Single shared template
- [ ] **Sub-agent Writing:** Different sub-agents author the writeups
- [ ] **Orchestration Control:** The orchestrator launches them

#### Phase 6.2 — Screencasts and Screenshots
- [ ] **Chain Screencast:** Screencast of the whole attack chain
- [ ] **Vuln Screencasts:** Screencast per vulnerability
- [ ] **Screenshots:** A set of screenshots as evidence
- [ ] **Folder Structure:** One folder for the chain + a folder per vulnerability

## Output Structure

### Folder: `/home/d/my/tornet/output`
- [ ] **chain_attack/**
  - [ ] `report.md` — Full writeup of the attack chain
  - [ ] `screen_cast.mp4` — Screencast of the chain
  - [ ] `screenshots/` — Screenshots of the chain
- [ ] **vulnerability_1/**
  - [ ] `report.md` — Writeup for vulnerability 1
  - [ ] `screen_cast.mp4` — Screencast of the vulnerability
  - [ ] `screenshots/` — Screenshots
- [ ] **vulnerability_N/**
  - [ ] `report.md` — Writeup for vulnerability N
  - [ ] `screen_cast.mp4` — Screencast of the vulnerability
  - [ ] `screenshots/` — Screenshots

## Finding Template

```markdown
# Create a vulnerability writeup

## 1. Identify the attack surface

## 2. Set the severity
- Attack vector
- Attack complexity
- Required privileges
- User interaction
- Scope
- Confidentiality
- Integrity
- Availability
- CVSS vector

## 3. Proof of concept
- Title: [subdomain.domain.com] {Vuln name} via/with/at {parameter/function}
- Maximum — 255 characters
- Description: Clear reproduction steps
- Summary
- Steps To Reproduce (1, 2, 3...)
- Supporting Material/References
- Insert images
- Attach files (up to 10, max 50MB)
```

## Agent Rules

### Orchestration Agent Rules
- [ ] **No Direct Tools:** The orchestrator CANNOT invoke tools/tool-calls
- [ ] **Sub-agent Only:** The orchestrator only assigns tasks to sub-agents
- [ ] **Task Delegation:** The orchestrator launches sub-agents
- [ ] **Phase Transitions:** The orchestrator performs transitions between phases
- [ ] **Context Management:** The orchestrator manages context via .md files

### Sub-agent Rules
- [ ] **Tool Usage:** Sub-agents use the tools in the sandbox
- [ ] **Rate Limit:** Limit 5 requests/sec for tools
- [ ] **Writeup Format:** Writeups follow the shared template
- [ ] **Orchestration Control:** Launched by the orchestrator

## Verification Checklist

- [ ] Only 2 providers (OpenCode + HNC)
- [ ] No other chains
- [ ] On 429 — timer + switch to HNC
- [ ] When the limit resets — return to OpenCode by priority
- [ ] Timer with a 1-minute buffer
- [ ] Orchestrator only launches sub-agents
- [ ] Phases 0-6.2 in the correct order
- [ ] Context via .md files
- [ ] Tools with a 5/sec limit
- [ ] Output structure in the `/output` folder
- [ ] Writeups follow the template

## Next Steps

1. Create the model routing modules
2. Implement the 429 + timer + fallback logic
3. Create the phase orchestration system
4. Implement the sub-agent launch mechanism
5. Create the writeup template
6. Set up the output structure
7. Test the whole pipeline
