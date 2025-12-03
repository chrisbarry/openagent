---
spec_version: "0.1.0"

agent:
  id: "com.example.my-agent"
  name: "My Agent"
  version: "1.0.0"
  description: "A brief description of what this agent does"

metadata:
  author: "Your Name or Organization"
  license: "MIT"
  homepage: "https://example.com/my-agent"
  tags:
    - "category1"
    - "category2"
  created: "2025-12-03T00:00:00Z"
  updated: "2025-12-03T00:00:00Z"

objectives:
  - "Primary objective the agent is designed to achieve"
  - "Secondary objective"
  - "Additional goals"

capabilities:
  - id: "capability-1"
    name: "Capability Name"
    description: "What this capability enables the agent to do"
  - id: "capability-2"
    name: "Another Capability"
    description: "Description of another capability"

tools:
  - id: "tool-1"
    name: "Tool Name"
    description: "What this tool does"
    required: true
    schema:
      type: "function"
      parameters:
        type: "object"
        properties:
          param1:
            type: "string"
            description: "Description of parameter"
        required: ["param1"]
  - id: "tool-2"
    name: "Another Tool"
    description: "Another tool description"
    required: false

knowledge_sources:
  - type: "database"
    name: "Primary Database"
    description: "Main data source for agent operations"
    connection:
      type: "postgresql"
      # Note: Do not include credentials in the spec
  - type: "api"
    name: "External API"
    description: "Third-party API for additional data"
  - type: "vector_store"
    name: "Knowledge Base"
    description: "Vector database for semantic search"

behavior:
  system_prompt: |
    You are a helpful assistant that [describe core behavior].
    
    Your primary responsibilities are:
    - Responsibility 1
    - Responsibility 2
    - Responsibility 3
    
    Always follow these guidelines:
    - Guideline 1
    - Guideline 2
  
  guardrails:
    - "Never share sensitive or personal information"
    - "Always verify information before providing answers"
    - "Decline requests that violate ethical guidelines"
  
  tone: "professional"
  
  policies:
    - "Prioritize user safety and privacy"
    - "Provide accurate information or acknowledge uncertainty"
    - "Escalate to human when appropriate"

interaction:
  modalities:
    - "text"
    - "voice"
  input_format: "natural language"
  output_format: "structured responses with markdown formatting"
  conversation_style: "multi-turn"
  human_in_loop: false

performance:
  latency_target_ms: 2000
  cost_target:
    max_per_interaction: 0.10
    currency: "USD"
  quality_metrics:
    - "Response accuracy"
    - "Task completion rate"
    - "User satisfaction score"

deployment:
  environments:
    - "production"
    - "staging"
    - "development"
  runtime_requirements:
    min_memory_mb: 512
    gpu_required: false
    frameworks:
      - "langchain"
      - "openai"

integrations:
  - protocol: "a2a"
    version: "1.0"
    endpoint: "https://api.example.com/agent"
  - protocol: "mcp"
    version: "1.0"
  - protocol: "rest"
    endpoint: "https://api.example.com/v1"

changelog:
  - version: "1.0.0"
    date: "2025-12-03T00:00:00Z"
    changes:
      - "Initial release"
      - "Core capabilities implemented"
---

# My Agent

## Overview

Provide a detailed description of your agent here. Explain:
- What problem it solves
- Who it's designed for
- How it works at a high level
- What makes it unique or valuable

## Use Cases

### Use Case 1: [Name]

Describe a specific scenario where this agent excels. Include:
- The user's goal
- How the agent helps
- Expected outcomes

**Example interaction:**
```
User: [Example user input]
Agent: [Example agent response]
```

### Use Case 2: [Name]

Another use case with similar detail.

### Use Case 3: [Name]

Additional use cases as needed.

## Capabilities in Detail

### [Capability Name]

Detailed explanation of this capability:
- How it works
- When to use it
- Limitations or considerations

### [Another Capability]

More details about additional capabilities.

## Limitations

Be transparent about what the agent cannot do:
- Known limitations
- Edge cases that may not work well
- Scenarios where human intervention is needed
- Performance constraints

## Configuration

### Environment Variables

If applicable, document required configuration:

```bash
AGENT_API_KEY=your_api_key
AGENT_ENDPOINT=https://api.example.com
```

### Optional Settings

Document any optional configuration parameters and their effects.

## Testing

### Validation Checklist

- [ ] Agent responds to basic queries
- [ ] All tools are accessible
- [ ] Knowledge sources are connected
- [ ] Guardrails are enforced
- [ ] Performance meets targets

### Test Scenarios

Provide specific test scenarios:

**Scenario 1: [Test Name]**
- Input: [Test input]
- Expected output: [Expected result]
- Success criteria: [How to verify]

## Examples

### Example 1: Basic Interaction

```
User: [Example question or request]

Agent: [Agent's response demonstrating core functionality]
```

### Example 2: Complex Task

```
User: [More complex request]

Agent: [Agent's multi-step response]
```

### Example 3: Error Handling

```
User: [Request that triggers guardrails or limitations]

Agent: [How agent handles the situation appropriately]
```

## Integration Guide

### Using with [Framework/Platform]

Step-by-step guide for integrating with specific platforms:

1. Install dependencies
2. Configure connection
3. Initialize agent
4. Example code

### API Reference

If the agent exposes an API, document key endpoints:

#### `POST /interact`

Request:
```json
{
  "message": "User input",
  "context": {}
}
```

Response:
```json
{
  "response": "Agent output",
  "metadata": {}
}
```

## Monitoring and Observability

Describe how to monitor the agent:
- Key metrics to track
- Logging approach
- Debugging tips

## Security Considerations

Document security-related information:
- Authentication requirements
- Data privacy measures
- Compliance considerations

## Roadmap

Future enhancements planned:
- [ ] Feature 1
- [ ] Feature 2
- [ ] Feature 3

## Support

How to get help:
- Documentation: [URL]
- Issues: [URL]
- Contact: [email or other contact method]

## Additional Resources

- [Link to related documentation]
- [Link to tutorials]
- [Link to community]

