# OpenAgent Documentation Index

Welcome to OpenAgent! This index will help you find what you need.

## 🚀 Getting Started

**New to OpenAgent?** Start here:

1. **[README.md](README.md)** - Overview and introduction
2. **[QUICKSTART.md](QUICKSTART.md)** - Create your first agent spec in 5 minutes
3. **[examples/](examples/)** - See real-world examples

## 📚 Core Documentation

### Specification
- **[SPECIFICATION.md](SPECIFICATION.md)** - Complete technical specification
- **[schema/openagent-v0.1.0.json](schema/openagent-v0.1.0.json)** - JSON Schema for validation

### Templates & Examples
- **[TEMPLATE.md](TEMPLATE.md)** - Complete template with all fields
- **[examples/pitch-deck-agent.md](examples/pitch-deck-agent.md)** - Complex conversational agent
- **[examples/customer-support-agent.md](examples/customer-support-agent.md)** - Production support agent

### Tools
- **[tools/validate.py](tools/validate.py)** - Python validator
- **[tools/requirements.txt](tools/requirements.txt)** - Python dependencies

## 🎯 By Use Case

### I want to...

#### Create my first agent spec
→ [QUICKSTART.md](QUICKSTART.md)

#### Understand the full specification
→ [SPECIFICATION.md](SPECIFICATION.md)

#### See examples
→ [examples/](examples/)

#### Validate my spec
→ Run `python tools/validate.py my-agent.md`

#### Understand how OpenAgent relates to A2A, MCP, etc.
→ [COMPARISON.md](COMPARISON.md)

#### Contribute to OpenAgent
→ [CONTRIBUTING.md](CONTRIBUTING.md)

#### Use OpenAgent in my project
→ [QUICKSTART.md](QUICKSTART.md) then [TEMPLATE.md](TEMPLATE.md)

## 📖 By Topic

### Understanding OpenAgent

| Topic | Document | Description |
|-------|----------|-------------|
| What is OpenAgent? | [README.md](README.md) | Overview and goals |
| Why use OpenAgent? | [README.md](README.md#why-openagent) | Benefits and use cases |
| How does it compare? | [COMPARISON.md](COMPARISON.md) | vs A2A, MCP, OpenAPI, etc. |

### Creating Specifications

| Topic | Document | Description |
|-------|----------|-------------|
| Quick start | [QUICKSTART.md](QUICKSTART.md) | 5-minute tutorial |
| Full template | [TEMPLATE.md](TEMPLATE.md) | Complete template |
| Required fields | [SPECIFICATION.md](SPECIFICATION.md#required-fields) | What you must include |
| Optional fields | [SPECIFICATION.md](SPECIFICATION.md#optional-fields) | What you can include |
| Best practices | [CONTRIBUTING.md](CONTRIBUTING.md#example-guidelines) | Guidelines for good specs |

### Examples

| Agent Type | Example | Description |
|------------|---------|-------------|
| Conversational | [pitch-deck-agent.md](examples/pitch-deck-agent.md) | Multi-turn conversation, content generation |
| Task-oriented | [customer-support-agent.md](examples/customer-support-agent.md) | Tools, escalation, human-in-loop |

### Validation

| Topic | Document | Description |
|-------|----------|-------------|
| Python validator | [tools/validate.py](tools/validate.py) | Validation tool |
| JSON Schema | [schema/openagent-v0.1.0.json](schema/openagent-v0.1.0.json) | Machine-readable schema |
| Validation rules | [SPECIFICATION.md](SPECIFICATION.md#validation) | What makes a spec valid |

### Contributing

| Topic | Document | Description |
|-------|----------|-------------|
| How to contribute | [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution guidelines |
| Proposing changes | [CONTRIBUTING.md](CONTRIBUTING.md#proposing-changes-to-the-specification) | How to suggest improvements |
| Building tools | [CONTRIBUTING.md](CONTRIBUTING.md#contributing-tools) | Create OpenAgent tools |

## 🔍 By Role

### Product Manager
You want to define what an agent should do:
1. Read [README.md](README.md) to understand OpenAgent
2. Follow [QUICKSTART.md](QUICKSTART.md) to create a spec
3. Focus on: `objectives`, `capabilities`, `behavior`, `interaction`

### Engineer
You want to implement an agent from a spec:
1. Read the agent's OpenAgent spec
2. Look at `tools`, `knowledge_sources`, `integrations`
3. Check `performance` requirements
4. See [COMPARISON.md](COMPARISON.md) for how OpenAgent relates to runtime protocols

### Technical Writer
You want to document an existing agent:
1. Start with [TEMPLATE.md](TEMPLATE.md)
2. Fill in the frontmatter with agent details
3. Write detailed documentation in Markdown
4. Validate with `python tools/validate.py`

### Team Lead
You want to standardize agent development:
1. Read [README.md](README.md) for the vision
2. Adopt OpenAgent as your team standard
3. Use [TEMPLATE.md](TEMPLATE.md) as the template
4. Add validation to your CI/CD pipeline

## 📋 Quick Reference

### File Structure
```
openagent/
├── README.md              # Start here
├── QUICKSTART.md          # 5-minute tutorial
├── SPECIFICATION.md       # Full spec
├── TEMPLATE.md            # Template to copy
├── COMPARISON.md          # vs other standards
├── CONTRIBUTING.md        # How to contribute
├── LICENSE                # MIT License
├── INDEX.md              # This file
├── examples/             # Example agents
│   ├── pitch-deck-agent.md
│   └── customer-support-agent.md
├── schema/               # JSON Schema
│   └── openagent-v0.1.0.json
└── tools/                # Validation tools
    ├── validate.py
    └── requirements.txt
```

### Key Concepts

| Concept | Description | Example |
|---------|-------------|---------|
| **Agent** | The AI system being defined | Customer support bot |
| **Capability** | High-level ability | "Answer questions", "Process returns" |
| **Tool** | Specific function/API | Database query, web search |
| **Behavior** | How the agent acts | System prompt, guardrails, tone |
| **Interaction** | How users communicate | Text, voice, multi-turn |

### Required Fields

Minimum valid spec:
```yaml
spec_version: "0.1.0"
agent:
  id: "com.example.my-agent"
  name: "My Agent"
  version: "1.0.0"
  description: "What it does"
capabilities:
  - id: "capability-1"
    name: "Capability"
    description: "What it enables"
```

### Common Commands

```bash
# Validate a spec
python tools/validate.py my-agent.md

# Create from template
cp TEMPLATE.md my-agent.md

# Install validator dependencies
pip install -r tools/requirements.txt
```

## 🔗 External Resources

### Related Standards
- [A2A Protocol](https://a2a.dev) - Agent-to-agent communication
- [Model Context Protocol](https://modelcontextprotocol.io) - Model-context integration
- [OpenAPI](https://www.openapis.org/) - API specification

### Inspiration
- OpenAPI for API specifications
- Docker Compose for service definitions
- Kubernetes manifests for declarative configuration

## 📞 Getting Help

### I have a question about...

**Using OpenAgent**
- Check [QUICKSTART.md](QUICKSTART.md)
- Look at [examples/](examples/)
- Open a discussion (link TBD)

**The specification**
- Read [SPECIFICATION.md](SPECIFICATION.md)
- Check [COMPARISON.md](COMPARISON.md)
- Open an issue (link TBD)

**Contributing**
- Read [CONTRIBUTING.md](CONTRIBUTING.md)
- Open an issue to discuss (link TBD)

**Validation errors**
- Check [SPECIFICATION.md](SPECIFICATION.md#validation)
- Look at [examples/](examples/) for correct format
- Run validator with `-v` for verbose output (coming soon)

## 🗺️ Roadmap

Current status: **v0.1.0 - Draft**

### Completed ✅
- [x] Core specification
- [x] Python validator
- [x] JSON Schema
- [x] Template and examples
- [x] Documentation

### In Progress 🚧
- [ ] Community feedback
- [ ] Additional examples
- [ ] Validator improvements

### Planned 📋
- [ ] Code generators (LangChain, OpenAI, etc.)
- [ ] IDE plugins
- [ ] Agent registry
- [ ] v1.0.0 stable release

## 📄 License

OpenAgent is released under the [MIT License](LICENSE).

---

**Ready to get started?** → [QUICKSTART.md](QUICKSTART.md)

**Have questions?** → Open an issue (link TBD)

**Want to contribute?** → [CONTRIBUTING.md](CONTRIBUTING.md)

