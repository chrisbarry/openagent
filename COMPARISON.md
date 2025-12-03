# OpenAgent vs Other Standards

This document compares OpenAgent to other agent-related standards and specifications to clarify how they complement each other.

## Quick Comparison

| Standard | Purpose | Scope | Format | When to Use |
|----------|---------|-------|--------|-------------|
| **OpenAgent** | Define what an agent *is* | Agent specification & documentation | Markdown + YAML | Documenting, versioning, and sharing agent definitions |
| **A2A** | Agent-to-agent communication | Runtime protocol | JSON-RPC over HTTP/SSE | When agents need to collaborate at runtime |
| **MCP** | Model-context integration | Tool & context protocol | JSON-RPC | Providing tools and context to LLMs |
| **OpenAPI** | API specification | REST API definition | YAML/JSON | Defining HTTP APIs |
| **Docker Compose** | Service orchestration | Container deployment | YAML | Deploying containerized services |

## Detailed Comparisons

### OpenAgent vs A2A (Agent2Agent)

**A2A** is Google's protocol for agent-to-agent communication at runtime.

#### A2A
- **Purpose**: Enable agents to communicate and collaborate
- **Scope**: Runtime protocol for task delegation and coordination
- **Format**: JSON-RPC over HTTP/SSE
- **Use case**: Agent A asks Agent B to perform a task

**Example A2A interaction:**
```json
{
  "jsonrpc": "2.0",
  "method": "task.create",
  "params": {
    "task": "Find candidates for software engineer role",
    "context": {...}
  }
}
```

#### OpenAgent
- **Purpose**: Define what an agent is (capabilities, behavior, constraints)
- **Scope**: Specification and documentation
- **Format**: Markdown with YAML frontmatter
- **Use case**: Document an agent's capabilities so others can understand or replicate it

**Example OpenAgent spec:**
```yaml
agent:
  id: "com.example.recruiter"
  name: "Recruiter Agent"
  
capabilities:
  - id: "candidate-search"
    name: "Candidate Search"
    description: "Find qualified candidates"
```

#### How They Work Together

1. **OpenAgent** defines what your agent can do
2. **A2A** enables your agent to communicate with other agents at runtime
3. An OpenAgent spec can declare A2A support:

```yaml
integrations:
  - protocol: "a2a"
    version: "1.0"
    endpoint: "https://api.example.com/agent"
```

**Analogy**: OpenAgent is like a resume (what you can do), A2A is like a phone call (how you communicate).

---

### OpenAgent vs MCP (Model Context Protocol)

**MCP** is Anthropic's protocol for providing tools and context to language models.

#### MCP
- **Purpose**: Connect LLMs to tools and data sources
- **Scope**: Tool invocation and context provision
- **Format**: JSON-RPC
- **Use case**: Give an LLM access to a database, API, or file system

**Example MCP tool:**
```json
{
  "name": "search_database",
  "description": "Search the customer database",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": {"type": "string"}
    }
  }
}
```

#### OpenAgent
- **Purpose**: Define the complete agent (not just tools)
- **Scope**: Agent specification including behavior, guardrails, objectives
- **Format**: Markdown with YAML frontmatter
- **Use case**: Document an entire agent system

#### How They Work Together

1. **OpenAgent** defines your agent's tools in the `tools` section
2. **MCP** provides the runtime implementation of those tools
3. An OpenAgent spec can reference MCP tools:

```yaml
tools:
  - id: "database-search"
    name: "Database Search"
    description: "Search customer database"
    schema:
      type: "mcp-tool"
      mcp_server: "customer-db-server"

integrations:
  - protocol: "mcp"
    version: "1.0"
```

**Analogy**: OpenAgent is like a job description (what the agent does), MCP is like the tools in a toolbox (what the agent uses).

---

### OpenAgent vs OpenAPI

**OpenAPI** (formerly Swagger) is a specification for REST APIs.

#### OpenAPI
- **Purpose**: Define HTTP API endpoints, parameters, responses
- **Scope**: REST API specification
- **Format**: YAML/JSON
- **Use case**: Document and generate code for REST APIs

**Example OpenAPI:**
```yaml
paths:
  /users/{id}:
    get:
      summary: Get user by ID
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
```

#### OpenAgent
- **Purpose**: Define an AI agent (which may expose an API)
- **Scope**: Complete agent specification
- **Format**: Markdown with YAML frontmatter
- **Use case**: Document an agent's capabilities, behavior, and interfaces

#### How They Work Together

1. **OpenAgent** defines the agent
2. **OpenAPI** defines the agent's HTTP API (if it has one)
3. An OpenAgent spec can reference an OpenAPI spec:

```yaml
integrations:
  - protocol: "rest"
    endpoint: "https://api.example.com/agent/v1"
    openapi_spec: "https://api.example.com/openapi.json"
```

**Analogy**: OpenAPI describes the API interface, OpenAgent describes the intelligent system behind it.

---

### OpenAgent vs Docker Compose

**Docker Compose** defines multi-container applications.

#### Docker Compose
- **Purpose**: Define and run multi-container Docker applications
- **Scope**: Container orchestration
- **Format**: YAML
- **Use case**: Deploy services with their dependencies

**Example Docker Compose:**
```yaml
services:
  web:
    image: nginx
    ports:
      - "80:80"
  database:
    image: postgres
```

#### OpenAgent
- **Purpose**: Define what an agent is (independent of deployment)
- **Scope**: Agent specification
- **Format**: Markdown with YAML frontmatter
- **Use case**: Document agent capabilities and behavior

#### How They Work Together

1. **OpenAgent** defines the agent logically
2. **Docker Compose** defines how to deploy it
3. They can live side-by-side:

```
my-agent/
  ├── openagent.md          # What the agent is
  ├── docker-compose.yml    # How to deploy it
  └── src/                  # Implementation
```

**Analogy**: OpenAgent is the blueprint, Docker Compose is the deployment plan.

---

## Complementary Standards

OpenAgent is designed to work **with** these standards, not replace them:

```
┌─────────────────────────────────────────┐
│         OpenAgent Specification         │
│  (What the agent is, what it can do)    │
└─────────────────────────────────────────┘
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
   ┌────────┐  ┌────────┐  ┌────────┐
   │  A2A   │  │  MCP   │  │OpenAPI │
   │Protocol│  │Protocol│  │  Spec  │
   └────────┘  └────────┘  └────────┘
   (Runtime    (Tools &    (HTTP API
    comms)     context)    interface)
```

## Use Case Examples

### Example 1: Customer Support Agent

**OpenAgent spec** defines:
- Agent capabilities (order lookup, returns, escalation)
- Behavior and guardrails
- Performance targets

**MCP** provides:
- Connection to order database
- Connection to knowledge base
- Ticket creation tool

**A2A** enables:
- Communication with billing agent
- Communication with shipping agent

**OpenAPI** exposes:
- REST API for web chat integration
- Webhook endpoints for notifications

### Example 2: Multi-Agent System

You have three agents: Researcher, Writer, Editor

**OpenAgent specs** define each agent:
- `researcher-agent.md` - Finds and verifies information
- `writer-agent.md` - Creates content
- `editor-agent.md` - Reviews and improves content

**A2A** enables them to collaborate:
- Writer asks Researcher for information
- Editor asks Writer to revise content

**MCP** provides tools:
- Researcher uses web search tool
- Writer uses document generation tool
- Editor uses grammar checking tool

## When to Use What

### Use OpenAgent when you want to:
- ✅ Document what your agent does
- ✅ Share agent specifications with your team
- ✅ Version control your agent definitions
- ✅ Generate implementations for different frameworks
- ✅ Create a catalog of agents
- ✅ Ensure consistency across agent development

### Use A2A when you want to:
- ✅ Enable agents to communicate at runtime
- ✅ Build multi-agent systems
- ✅ Delegate tasks between agents
- ✅ Coordinate agent actions

### Use MCP when you want to:
- ✅ Give your agent access to tools
- ✅ Connect your agent to data sources
- ✅ Provide context to your LLM
- ✅ Standardize tool interfaces

### Use OpenAPI when you want to:
- ✅ Define HTTP API endpoints
- ✅ Generate API client code
- ✅ Document REST APIs
- ✅ Enable API discovery

## Summary

| Question | Answer |
|----------|--------|
| What is my agent? | **OpenAgent** |
| How do agents talk to each other? | **A2A** |
| What tools does my agent use? | **MCP** (runtime) + **OpenAgent** (spec) |
| What's my agent's HTTP API? | **OpenAPI** |
| How do I deploy my agent? | **Docker Compose** / Kubernetes |

**Bottom line**: OpenAgent is the "source of truth" for what your agent is. Other standards handle runtime communication, tool integration, and deployment.

