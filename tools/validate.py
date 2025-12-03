#!/usr/bin/env python3
"""
OpenAgent Specification Validator

Validates OpenAgent specification files for correctness and completeness.
"""

import sys
import yaml
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Tuple


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


class OpenAgentValidator:
    """Validator for OpenAgent specifications"""
    
    REQUIRED_FIELDS = {
        'spec_version': str,
        'agent': dict,
    }
    
    REQUIRED_AGENT_FIELDS = {
        'id': str,
        'name': str,
        'version': str,
        'description': str,
    }
    
    REQUIRED_CAPABILITY_FIELDS = {
        'id': str,
        'name': str,
        'description': str,
    }
    
    REQUIRED_TOOL_FIELDS = {
        'id': str,
        'name': str,
        'description': str,
    }
    
    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.frontmatter: Dict[str, Any] = {}
        self.body: str = ""
        
    def validate(self) -> Tuple[bool, List[str], List[str]]:
        """
        Validate the OpenAgent specification file.
        
        Returns:
            Tuple of (is_valid, errors, warnings)
        """
        try:
            self._read_file()
            self._validate_frontmatter()
            self._validate_body()
            
            return len(self.errors) == 0, self.errors, self.warnings
            
        except Exception as e:
            self.errors.append(f"Unexpected error: {str(e)}")
            return False, self.errors, self.warnings
    
    def _read_file(self):
        """Read and parse the markdown file with YAML frontmatter"""
        if not self.filepath.exists():
            raise ValidationError(f"File not found: {self.filepath}")
        
        content = self.filepath.read_text(encoding='utf-8')
        
        # Check for frontmatter
        if not content.startswith('---'):
            raise ValidationError("File must start with YAML frontmatter (---)")
        
        # Split frontmatter and body
        parts = content.split('---', 2)
        if len(parts) < 3:
            raise ValidationError("Invalid frontmatter format")
        
        # Parse YAML frontmatter
        try:
            self.frontmatter = yaml.safe_load(parts[1])
            if self.frontmatter is None:
                self.frontmatter = {}
        except yaml.YAMLError as e:
            raise ValidationError(f"Invalid YAML in frontmatter: {str(e)}")
        
        self.body = parts[2].strip()
    
    def _validate_frontmatter(self):
        """Validate the YAML frontmatter"""
        # Check required top-level fields
        for field, expected_type in self.REQUIRED_FIELDS.items():
            if field not in self.frontmatter:
                self.errors.append(f"Missing required field: {field}")
            elif not isinstance(self.frontmatter[field], expected_type):
                self.errors.append(
                    f"Field '{field}' must be of type {expected_type.__name__}"
                )
        
        # Validate spec_version
        if 'spec_version' in self.frontmatter:
            if not re.match(r'^\d+\.\d+\.\d+$', self.frontmatter['spec_version']):
                self.errors.append(
                    "spec_version must follow semantic versioning (e.g., '0.1.0')"
                )
        
        # Validate agent section
        if 'agent' in self.frontmatter:
            self._validate_agent_section()
        
        # Validate capabilities
        if 'capabilities' in self.frontmatter:
            self._validate_capabilities()
        
        # Validate tools
        if 'tools' in self.frontmatter:
            self._validate_tools()
        
        # Validate dates
        self._validate_dates()
        
        # Check for recommended fields
        if 'objectives' not in self.frontmatter:
            self.warnings.append("Consider adding 'objectives' field")
        
        if 'capabilities' not in self.frontmatter:
            self.warnings.append("Consider adding 'capabilities' field")
    
    def _validate_agent_section(self):
        """Validate the agent section"""
        agent = self.frontmatter['agent']
        
        for field, expected_type in self.REQUIRED_AGENT_FIELDS.items():
            if field not in agent:
                self.errors.append(f"Missing required agent field: {field}")
            elif not isinstance(agent[field], expected_type):
                self.errors.append(
                    f"Agent field '{field}' must be of type {expected_type.__name__}"
                )
        
        # Validate agent.id format (reverse domain notation recommended)
        if 'id' in agent:
            if not re.match(r'^[a-z0-9.-]+$', agent['id']):
                self.warnings.append(
                    "agent.id should use reverse domain notation (e.g., 'com.example.agent')"
                )
        
        # Validate agent.version (semantic versioning)
        if 'version' in agent:
            if not re.match(r'^\d+\.\d+\.\d+', agent['version']):
                self.errors.append(
                    "agent.version must follow semantic versioning (e.g., '1.0.0')"
                )
    
    def _validate_capabilities(self):
        """Validate capabilities array"""
        capabilities = self.frontmatter['capabilities']
        
        if not isinstance(capabilities, list):
            self.errors.append("capabilities must be an array")
            return
        
        capability_ids = set()
        for i, cap in enumerate(capabilities):
            if not isinstance(cap, dict):
                self.errors.append(f"capabilities[{i}] must be an object")
                continue
            
            for field, expected_type in self.REQUIRED_CAPABILITY_FIELDS.items():
                if field not in cap:
                    self.errors.append(
                        f"capabilities[{i}] missing required field: {field}"
                    )
                elif not isinstance(cap[field], expected_type):
                    self.errors.append(
                        f"capabilities[{i}].{field} must be of type {expected_type.__name__}"
                    )
            
            # Check for duplicate IDs
            if 'id' in cap:
                if cap['id'] in capability_ids:
                    self.errors.append(
                        f"Duplicate capability ID: {cap['id']}"
                    )
                capability_ids.add(cap['id'])
    
    def _validate_tools(self):
        """Validate tools array"""
        tools = self.frontmatter['tools']
        
        if not isinstance(tools, list):
            self.errors.append("tools must be an array")
            return
        
        tool_ids = set()
        for i, tool in enumerate(tools):
            if not isinstance(tool, dict):
                self.errors.append(f"tools[{i}] must be an object")
                continue
            
            for field, expected_type in self.REQUIRED_TOOL_FIELDS.items():
                if field not in tool:
                    self.errors.append(
                        f"tools[{i}] missing required field: {field}"
                    )
                elif not isinstance(tool[field], expected_type):
                    self.errors.append(
                        f"tools[{i}].{field} must be of type {expected_type.__name__}"
                    )
            
            # Check for duplicate IDs
            if 'id' in tool:
                if tool['id'] in tool_ids:
                    self.errors.append(f"Duplicate tool ID: {tool['id']}")
                tool_ids.add(tool['id'])
    
    def _validate_dates(self):
        """Validate ISO 8601 date formats"""
        date_fields = []
        
        if 'metadata' in self.frontmatter:
            metadata = self.frontmatter['metadata']
            if 'created' in metadata:
                date_fields.append(('metadata.created', metadata['created']))
            if 'updated' in metadata:
                date_fields.append(('metadata.updated', metadata['updated']))
        
        if 'changelog' in self.frontmatter:
            for i, entry in enumerate(self.frontmatter['changelog']):
                if isinstance(entry, dict) and 'date' in entry:
                    date_fields.append((f'changelog[{i}].date', entry['date']))
        
        for field_name, date_value in date_fields:
            if not isinstance(date_value, str):
                self.errors.append(f"{field_name} must be a string")
                continue
            
            try:
                datetime.fromisoformat(date_value.replace('Z', '+00:00'))
            except ValueError:
                self.errors.append(
                    f"{field_name} must be in ISO 8601 format (e.g., '2025-12-03T00:00:00Z')"
                )
    
    def _validate_body(self):
        """Validate the markdown body"""
        if not self.body:
            self.warnings.append("Markdown body is empty - consider adding documentation")
            return
        
        # Check for recommended sections
        recommended_sections = [
            'Overview',
            'Use Cases',
            'Limitations',
            'Examples',
        ]
        
        for section in recommended_sections:
            if f"# {section}" not in self.body and f"## {section}" not in self.body:
                self.warnings.append(f"Consider adding a '{section}' section to the documentation")


def main():
    """Main entry point for the validator"""
    if len(sys.argv) < 2:
        print("Usage: validate.py <openagent-file.md>")
        sys.exit(1)
    
    filepath = sys.argv[1]
    validator = OpenAgentValidator(filepath)
    is_valid, errors, warnings = validator.validate()
    
    print(f"Validating: {filepath}")
    print("-" * 60)
    
    if errors:
        print(f"\n❌ ERRORS ({len(errors)}):")
        for error in errors:
            print(f"  • {error}")
    
    if warnings:
        print(f"\n⚠️  WARNINGS ({len(warnings)}):")
        for warning in warnings:
            print(f"  • {warning}")
    
    if is_valid:
        print("\n✅ Validation passed!")
        sys.exit(0)
    else:
        print(f"\n❌ Validation failed with {len(errors)} error(s)")
        sys.exit(1)


if __name__ == '__main__':
    main()

