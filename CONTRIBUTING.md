# Contributing to OpenAgent

Thank you for your interest in contributing to OpenAgent! This document provides guidelines for contributing to the specification.

## How to Contribute

There are many ways to contribute:

1. **Use OpenAgent** - Create specs for your agents and share feedback
2. **Report Issues** - Found a problem? Let us know
3. **Suggest Improvements** - Have ideas for the spec? We'd love to hear them
4. **Contribute Examples** - Share your agent specifications as examples
5. **Improve Documentation** - Help make the docs clearer
6. **Build Tools** - Create tools that work with OpenAgent specs

## Getting Started

1. Read the [SPECIFICATION.md](SPECIFICATION.md) to understand the format
2. Try the [QUICKSTART.md](QUICKSTART.md) to create your first spec
3. Look at [examples/](examples/) for inspiration
4. Join the discussion (links TBD)

## Proposing Changes to the Specification

OpenAgent is a community-driven specification. Here's how to propose changes:

### Minor Changes

For small improvements (typos, clarifications, examples):

1. Open an issue describing the change
2. If approved, submit a pull request
3. Changes can be merged quickly

### Major Changes

For significant changes (new fields, breaking changes):

1. **Open an issue** describing:
   - The problem you're solving
   - Your proposed solution
   - Impact on existing specs
   - Examples of the change

2. **Discuss** with the community:
   - Gather feedback
   - Refine the proposal
   - Consider alternatives

3. **Create a proposal document**:
   - Detailed specification of the change
   - Migration path for existing specs
   - Updated examples

4. **Submit a pull request**:
   - Update SPECIFICATION.md
   - Update TEMPLATE.md if needed
   - Add examples
   - Update validator if needed
   - Update CHANGELOG.md

5. **Review process**:
   - Community review (minimum 2 weeks)
   - Address feedback
   - Approval by maintainers

## Versioning

OpenAgent follows semantic versioning:

- **Patch** (0.1.0 → 0.1.1): Bug fixes, clarifications, non-breaking changes
- **Minor** (0.1.0 → 0.2.0): New optional fields, backward-compatible additions
- **Major** (0.1.0 → 1.0.0): Breaking changes, required field changes

### Backward Compatibility

We strive to maintain backward compatibility:

- ✅ Adding optional fields is OK
- ✅ Adding new enum values is OK
- ✅ Clarifying documentation is OK
- ❌ Removing fields requires major version bump
- ❌ Changing field types requires major version bump
- ❌ Making optional fields required requires major version bump

## Contributing Examples

We love seeing real-world agent specifications! To contribute an example:

1. Create your OpenAgent spec
2. Validate it: `python tools/validate.py your-agent.md`
3. Ensure it includes:
   - Complete frontmatter
   - Detailed documentation
   - Use cases
   - Examples
4. Remove any sensitive information (credentials, internal URLs)
5. Submit a pull request to `examples/`

### Example Guidelines

Good examples:
- ✅ Demonstrate specific use cases
- ✅ Show best practices
- ✅ Include detailed documentation
- ✅ Are realistic and practical
- ✅ Cover different domains (support, sales, research, etc.)

Avoid:
- ❌ Toy examples that don't reflect real use
- ❌ Incomplete specifications
- ❌ Proprietary or sensitive information
- ❌ Overly complex examples for beginners

## Contributing Tools

Building tools for OpenAgent? Great! Here are some ideas:

### Tool Ideas

- **Validators** in other languages (JavaScript, Go, Rust)
- **Code generators** (generate LangChain, AutoGPT, etc. from specs)
- **Converters** (convert between OpenAgent and other formats)
- **Diff tools** (compare agent versions)
- **Registry** (publish and discover agents)
- **IDE plugins** (syntax highlighting, validation)
- **CI/CD integrations** (validate specs in pipelines)

### Tool Guidelines

1. **Follow the spec** - Use the JSON Schema for validation
2. **Be permissive** - Accept valid specs, warn on recommendations
3. **Provide good errors** - Help users fix problems
4. **Document well** - Make it easy for others to use
5. **Open source** - Share your tools with the community

## Code Style

### Python

- Follow PEP 8
- Use type hints
- Write docstrings
- Add tests for new features

### Markdown

- Use ATX-style headers (`#` not `===`)
- One sentence per line (makes diffs cleaner)
- Use fenced code blocks with language tags
- Keep lines under 100 characters when possible

### YAML

- Use 2-space indentation
- Quote strings when they contain special characters
- Use `|` for multi-line strings
- Keep consistent ordering (see TEMPLATE.md)

## Testing

Before submitting a pull request:

1. **Validate examples**: Run the validator on all examples
   ```bash
   python tools/validate.py examples/*.md
   ```

2. **Test the validator**: If you changed the validator, test it
   ```bash
   python tools/validate.py examples/pitch-deck-agent.md
   python tools/validate.py examples/customer-support-agent.md
   ```

3. **Check documentation**: Ensure docs are clear and accurate

4. **Update CHANGELOG.md**: Document your changes

## Documentation

When updating documentation:

- **Be clear and concise** - Avoid jargon
- **Provide examples** - Show, don't just tell
- **Consider beginners** - Not everyone is an expert
- **Link related content** - Help users find more information
- **Keep it current** - Update docs when the spec changes

## Community Guidelines

- **Be respectful** - Treat everyone with respect
- **Be constructive** - Provide helpful feedback
- **Be patient** - Not everyone has the same experience level
- **Be open-minded** - Consider different perspectives
- **Be collaborative** - We're building this together

## Questions?

- **Specification questions**: Open an issue
- **Usage questions**: Check QUICKSTART.md or open a discussion
- **Bug reports**: Open an issue with details
- **Feature requests**: Open an issue with your proposal

## Recognition

Contributors will be recognized in:
- CHANGELOG.md for their contributions
- README.md contributors section (coming soon)
- Release notes

## License

By contributing to OpenAgent, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to OpenAgent! Together we're building a better way to define and share AI agents.

