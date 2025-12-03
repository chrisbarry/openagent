# OpenAgent Quick Start Guide

Get started with OpenAgent in 5 minutes.

## What is OpenAgent?

OpenAgent is a specification format for defining AI agents in a portable, technology-agnostic way. Think of it as a "blueprint" for your agent that can be:
- Read by humans as documentation
- Parsed by machines for validation
- Used to generate implementations across different frameworks
- Shared and versioned like code

## Installation

### Prerequisites

- Python 3.7+ (for the validator)
- A text editor

### Install the Validator

```bash
cd openagent/tools
pip install -r requirements.txt
```

## Create Your First Agent

### Step 1: Copy the Template

```bash
cp openagent/TEMPLATE.md my-agent.md
```

### Step 2: Edit the Frontmatter

Open `my-agent.md` and edit the YAML frontmatter at the top:

```yaml
---
spec_version: "0.1.0"

agent:
  id: "com.mycompany.my-agent"  # Use reverse domain notation
  name: "My Agent"
  version: "1.0.0"
  description: "A brief description of what your agent does"

capabilities:
  - id: "capability-1"
    name: "Main Capability"
    description: "What this capability enables"
---
```

**Key fields to customize:**
- `agent.id`: Unique identifier (use reverse domain notation like `com.yourcompany.agent-name`)
- `agent.name`: Human-readable name
- `agent.description`: What does your agent do?
- `capabilities`: What can your agent do?

### Step 3: Add Documentation

Below the frontmatter (after the `---`), write documentation in Markdown:

```markdown
# My Agent

## Overview

Describe what your agent does, who it's for, and why it's useful.

## Use Cases

### Use Case 1: [Name]

Describe a specific scenario where your agent helps.

## Limitations

Be honest about what your agent can't do.
```

### Step 4: Validate

```bash
python openagent/tools/validate.py my-agent.md
```

You should see:
```
✅ Validation passed!
```

## Example: Simple Greeting Agent

Here's a minimal example:

```yaml
---
spec_version: "0.1.0"

agent:
  id: "com.example.greeter"
  name: "Greeting Agent"
  version: "1.0.0"
  description: "A friendly agent that greets users in multiple languages"

capabilities:
  - id: "multilingual-greeting"
    name: "Multilingual Greeting"
    description: "Greet users in English, Spanish, French, German, and Japanese"

behavior:
  system_prompt: |
    You are a friendly greeting agent. When a user says hello, greet them 
    warmly and ask how you can help. You can greet in multiple languages.
  
  tone: "friendly and welcoming"

interaction:
  modalities:
    - "text"
  conversation_style: "single-turn"
---

# Greeting Agent

## Overview

A simple agent that greets users warmly in multiple languages.

## Use Cases

### Use Case 1: Welcome New Users

When a user first interacts with your application, the Greeting Agent 
provides a warm welcome and sets a friendly tone.

**Example:**
```
User: Hello!
Agent: Hello! Welcome! How can I help you today?
```

## Limitations

- Only supports 5 languages
- Single-turn interactions only
- No context retention between greetings
```

Save this as `greeter.md` and validate:

```bash
python openagent/tools/validate.py greeter.md
```

## Next Steps

### 1. Explore Examples

Check out the example agents:
- `examples/pitch-deck-agent.md` - Complex conversational agent
- `examples/customer-support-agent.md` - Production-ready support agent

### 2. Add More Details

Enhance your specification with:
- **Tools**: What APIs or functions can your agent call?
- **Knowledge Sources**: What data does it access?
- **Performance Targets**: How fast should it respond?
- **Guardrails**: What should it never do?

### 3. Version Your Agent

As your agent evolves, update the version and changelog:

```yaml
agent:
  version: "1.1.0"

changelog:
  - version: "1.1.0"
    date: "2025-12-10T00:00:00Z"
    changes:
      - "Added Spanish language support"
      - "Improved response time"
  
  - version: "1.0.0"
    date: "2025-12-03T00:00:00Z"
    changes:
      - "Initial release"
```

### 4. Share Your Agent

OpenAgent specifications are just Markdown files, so you can:
- Commit them to Git
- Share them in documentation
- Publish them to a registry (coming soon)
- Use them to generate implementations

## Common Patterns

### Pattern 1: Conversational Agent

```yaml
interaction:
  modalities:
    - "text"
    - "voice"
  conversation_style: "multi-turn"
  human_in_loop: false

behavior:
  system_prompt: |
    You are a helpful assistant that...
```

### Pattern 2: Task-Oriented Agent

```yaml
interaction:
  conversation_style: "task-oriented"
  human_in_loop: true

tools:
  - id: "task-executor"
    name: "Task Executor"
    description: "Execute specific tasks"
    required: true
```

### Pattern 3: Agent with External Tools

```yaml
tools:
  - id: "web-search"
    name: "Web Search"
    description: "Search the web for information"
    required: false
    schema:
      type: "function"
      parameters:
        type: "object"
        properties:
          query:
            type: "string"
        required: ["query"]
```

## Validation Tips

The validator checks for:

✅ **Required fields**: `spec_version`, `agent`, `capabilities`  
✅ **Semantic versioning**: `1.0.0` format  
✅ **ISO 8601 dates**: `2025-12-03T00:00:00Z`  
✅ **Unique IDs**: No duplicate capability or tool IDs  

Common errors:

❌ Missing required fields
```yaml
agent:
  name: "My Agent"  # Missing: id, version, description
```

❌ Invalid version format
```yaml
agent:
  version: "1.0"  # Should be: "1.0.0"
```

❌ Invalid date format
```yaml
metadata:
  created: "2025-12-03"  # Should be: "2025-12-03T00:00:00Z"
```

## FAQ

### Q: Do I need to fill in every field?

No! Only `spec_version`, `agent`, and `capabilities` are required. Add other fields as needed.

### Q: Can I add custom fields?

Yes! Prefix them with `x-`:

```yaml
x-internal-id: "12345"
x-team: "ai-team"
```

### Q: How do I version my agent?

Use semantic versioning:
- `1.0.0` → `1.0.1`: Bug fixes
- `1.0.0` → `1.1.0`: New features
- `1.0.0` → `2.0.0`: Breaking changes

### Q: Can I use this with my existing agent framework?

Yes! OpenAgent is framework-agnostic. You can:
1. Write the spec for your existing agent (documentation)
2. Use the spec to generate code for your framework (coming soon)
3. Use the spec to migrate between frameworks

### Q: Where should I store these files?

Common patterns:
- `docs/openagent.md` - In your project docs
- `agents/my-agent/openagent.md` - Alongside agent code
- `specs/agents/` - Dedicated specs directory

## Resources

- **Full Specification**: See `SPECIFICATION.md`
- **Template**: See `TEMPLATE.md`
- **Examples**: See `examples/`
- **Schema**: See `schema/openagent-v0.1.0.json`

## Getting Help

- Read the full specification: `SPECIFICATION.md`
- Check examples: `examples/`
- Run the validator: `python tools/validate.py your-agent.md`

---

**Ready to create your agent?** Start with the template and customize it for your use case!

