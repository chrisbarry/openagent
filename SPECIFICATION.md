# OpenAgent Specification v0.1.0

## Overview

OpenAgent is an open specification for defining AI agents in a technology-agnostic, portable format. It uses Markdown with YAML frontmatter to provide both human-readable documentation and machine-parseable metadata.

## Goals

- **Portability**: Agent definitions can be transferred between different agentic frameworks and platforms
- **Clarity**: Human-readable format that serves as both specification and documentation
- **Validation**: Machine-parseable structure that can be validated programmatically
- **Versioning**: Built-in support for tracking agent evolution over time
- **Interoperability**: Standard format for tools, capabilities, and interfaces

## Format

OpenAgent specifications are written as Markdown files with YAML frontmatter. The frontmatter contains structured metadata, while the Markdown body provides detailed documentation.

## Specification Structure

### Required Fields

#### `spec_version` (string)
The version of the OpenAgent specification being used (e.g., `"0.1.0"`).

#### `agent` (object)
Core agent identification and metadata.

- **`id`** (string, required): Unique identifier for the agent (e.g., `"com.example.pitch-deck-agent"`)
- **`name`** (string, required): Human-readable name
- **`version`** (string, required): Agent version (semantic versioning recommended)
- **`description`** (string, required): Brief description of the agent's purpose

#### `capabilities` (array)
List of high-level capabilities the agent possesses.

- **`id`** (string, required): Unique capability identifier
- **`name`** (string, required): Human-readable capability name
- **`description`** (string, required): What this capability does

### Optional Fields

#### `metadata` (object)
Additional metadata about the agent.

- **`author`** (string): Creator or organization
- **`license`** (string): License type
- **`homepage`** (string): URL to agent documentation or homepage
- **`tags`** (array of strings): Categorization tags
- **`created`** (string): ISO 8601 date
- **`updated`** (string): ISO 8601 date

#### `objectives` (array of strings)
Primary goals and objectives the agent is designed to achieve.

#### `tools` (array)
Specific tools and functions the agent can invoke.

- **`id`** (string, required): Unique tool identifier
- **`name`** (string, required): Tool name
- **`description`** (string, required): What the tool does
- **`schema`** (object, optional): JSON Schema or OpenAPI-style definition of inputs/outputs
- **`required`** (boolean, optional): Whether this tool is required for the agent to function

#### `knowledge_sources` (array)
Data sources and knowledge bases the agent can access.

- **`type`** (string, required): Type of source (e.g., `"database"`, `"api"`, `"document"`, `"vector_store"`)
- **`name`** (string, required): Source name
- **`description`** (string, optional): Details about the source
- **`connection`** (object, optional): Connection details (should not include credentials)

#### `behavior` (object)
Behavioral guidelines and constraints.

- **`system_prompt`** (string, optional): Core system instructions
- **`guardrails`** (array of strings, optional): Safety and ethical constraints
- **`tone`** (string, optional): Communication style (e.g., `"professional"`, `"casual"`, `"technical"`)
- **`policies`** (array of strings, optional): Decision-making policies

#### `interaction` (object)
How the agent interacts with users and other systems.

- **`modalities`** (array of strings): Supported interaction modes (e.g., `"text"`, `"voice"`, `"video"`)
- **`input_format`** (string, optional): Expected input format
- **`output_format`** (string, optional): Output format
- **`conversation_style`** (string, optional): `"single-turn"`, `"multi-turn"`, `"task-oriented"`
- **`human_in_loop`** (boolean, optional): Whether human approval is required

#### `performance` (object)
Performance expectations and constraints.

- **`latency_target_ms`** (number, optional): Target response time in milliseconds
- **`cost_target`** (object, optional): Cost constraints
  - **`max_per_interaction`** (number): Maximum cost per interaction
  - **`currency`** (string): Currency code (e.g., `"USD"`)
- **`quality_metrics`** (array of strings, optional): How success is measured

#### `deployment` (object)
Deployment and runtime information.

- **`environments`** (array of strings, optional): Target environments (e.g., `"production"`, `"staging"`, `"development"`)
- **`runtime_requirements`** (object, optional): Technical requirements
  - **`min_memory_mb`** (number): Minimum memory required
  - **`gpu_required`** (boolean): Whether GPU is needed
  - **`frameworks`** (array of strings): Compatible frameworks

#### `integrations` (array)
External systems and protocols the agent integrates with.

- **`protocol`** (string, required): Protocol name (e.g., `"a2a"`, `"mcp"`, `"rest"`)
- **`version`** (string, optional): Protocol version
- **`endpoint`** (string, optional): Integration endpoint

#### `changelog` (array)
Version history and changes.

- **`version`** (string, required): Version number
- **`date`** (string, required): ISO 8601 date
- **`changes`** (array of strings, required): List of changes

## Markdown Body

The Markdown body following the YAML frontmatter should contain:

1. **Overview**: Detailed description of the agent
2. **Use Cases**: Specific scenarios where the agent excels
3. **Limitations**: Known limitations and constraints
4. **Examples**: Example interactions or usage patterns
5. **Configuration**: Any additional configuration details
6. **Testing**: How to test or validate the agent
7. **Additional Documentation**: Any other relevant information

## Example

See `TEMPLATE.md` for a complete example.

## Validation

OpenAgent specifications can be validated using the provided validator tool (see `tools/validate.py`).

A valid OpenAgent specification must:
- Include all required fields
- Use valid YAML syntax in frontmatter
- Use valid Markdown syntax in body
- Follow semantic versioning for `agent.version`
- Use ISO 8601 format for dates
- Have unique IDs for capabilities and tools

## Extensibility

Organizations can extend the specification with custom fields by prefixing them with `x-`:

```yaml
x-company-specific-field: value
```

Custom fields should be documented in the Markdown body.

## File Naming Convention

OpenAgent specification files should be named:
- `openagent.md` for the primary specification
- `openagent-{variant}.md` for variants (e.g., `openagent-production.md`)

## Version History

- **0.1.0** (2025-12-03): Initial specification release

## Contributing

OpenAgent is an open specification. Contributions and feedback are welcome at [repository URL].

## License

This specification is released under [LICENSE TBD].

