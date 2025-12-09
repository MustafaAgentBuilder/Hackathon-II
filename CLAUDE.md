# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **Spec-Driven Development (SDD) template project** for Hackathon II, Phase 1. It implements the SpecKit methodology - a structured framework for building software products through rigorous specification-first practices. This is not an application but rather a meta-framework for disciplined software development.

## Core Architecture

### Spec-Driven Development Workflow

The project follows a strict 6-phase development cycle:

1. **Specification** (`/sp.specify`) - Create detailed feature specifications from user descriptions
2. **Clarification** (`/sp.clarify`) - Resolve ambiguities and refine requirements
3. **Planning** (`/sp.plan`) - Generate implementation plans and architecture decisions
4. **Tasks** (`/sp.tasks`) - Break down implementation into testable tasks
5. **Implementation** (`/sp.implement`) - Execute the development plan
6. **Architecture Records** (`/sp.adr`) - Document significant technical decisions

### Key Components

- **`.specify/`** - Core framework containing templates, automation scripts, and project memory
- **`.claude/commands/`** - Claude AI integration commands for each development phase
- **`specs/`** - Feature specifications and implementation plans (auto-generated)
- **`history/`** - Prompt History Records (PHRs) and Architecture Decision Records (ADRs)

## Essential Commands

### Feature Development

Start a new feature:
```bash
/sp.specify Add user authentication system with OAuth2 support
```

Clarify requirements:
```bash
/sp.clarify
```

Plan implementation:
```bash
/sp.plan
```

Generate tasks:
```bash
/sp.tasks
```

Implement features:
```bash
/sp.implement
```

Document architecture decisions:
```bash
/sp.adr "OAuth2 Integration Strategy"
```

### Project Management

Generate actionable task list:
```bash
/sp.tasks
```

Create project constitution:
```bash
/sp.constitution
```

Record AI interactions:
```bash
/sp.phr
```

Commit work and create PR:
```bash
/sp.git.commit_pr
```

## Branch Naming Convention

All feature branches follow the pattern: `###-feature-name`

- `###` - Zero-padded 3-digit feature number (auto-incremented)
- `feature-name` - kebab-case short description (2-4 words recommended)

Examples:
- `001-user-auth`
- `042-payment-gateway`
- `999-dashboard-redesign`

## Automation Scripts

### PowerShell Scripts (Windows Primary)

 located in `.specify/scripts/powershell/`:

- `create-new-feature.ps1` - Creates feature branches and spec files
- `check-prerequisites.ps1` - Validates development environment
- `common.ps1` - Shared utilities and functions

### Script Usage

```powershell
# Create new feature with auto-detection
.\.specify\scripts\powershell\create-new-feature.ps1 "Add user authentication system"

# Create with custom short name
.\.specify\scripts\powershell\create-new-feature.ps1 "Implement OAuth2" -ShortName "oauth2-integration"

# JSON output for automation
.\.specify\scripts\powershell\create-new-feature.ps1 "Feature description" -Json
```

## Template System

### Core Templates

All templates located in `.specify/templates/`:

- `spec-template.md` - Feature specification structure
- `plan-template.md` - Implementation plan format
- `tasks-template.md` - Task breakdown template
- `adr-template.md` - Architecture decision record format
- `phr-template.prompt.md` - Prompt History Record template

### Template Quality Gates

Each template includes:
- Mandatory sections with validation criteria
- Quality checklists for each phase
- Progressive enhancement patterns
- Clear handoff points between phases

## Development Principles

### Spec-First Mandate

- **WHAT before HOW** - User needs defined before technical solutions
- **Technology agnostic** - Specifications written for business stakeholders
- **Testable requirements** - Every requirement must have clear acceptance criteria
- **Measurable outcomes** - Success criteria defined in user-centric metrics

### Quality Assurance

- Maximum 3 `[NEEDS CLARIFICATION]` markers per specification
- Automated validation checklists for each phase
- Progressive disclosure of complexity
- Peer review gates at phase transitions

### Documentation Standards

- All user inputs recorded in Prompt History Records (PHRs)
- Significant architectural decisions documented in ADRs
- Traceability from user request to implementation
- Continuous improvement through pattern recognition

## File Structure Patterns

```
specs/###-feature-name/
├── spec.md           # Feature specification
├── plan.md           # Implementation plan
├── tasks.md          # Task breakdown
└── checklists/
    ├── requirements.md    # Spec validation
    ├── design.md          # Architecture validation
    └── implementation.md  # Task completion validation

history/prompts/###-feature-name/
└── <ID>-<slug>.<stage>.prompt.md  # PHRs by stage

history/adr/
└── <ID>-<slug>.adr.md              # Architecture decisions
```

## Environment Variables

- `SPECIFY_FEATURE` - Auto-set to current feature branch name
- Used by automation scripts for context awareness

## Git Integration

### Automated Branch Management

- Remote branch detection and numbering
- Conflict prevention through intelligent numbering
- Seamless integration with GitHub flow
- Automatic fetching of latest branch information

### Commit Standards

- Conventional commit format encouraged
- Automatic PR generation with structured summaries
- Integration with PHRs for traceability

## Quality Validation

### Specification Quality Gates

- No implementation details in specifications
- All requirements testable and unambiguous
- Success criteria measurable and technology-agnostic
- Maximum 3 clarification requests

### Implementation Quality Gates

- Red-Green-Refactor TDD cycle mandatory
- Integration tests for contract changes
- Observable behavior with structured logging
- Performance budgets defined and monitored

## Troubleshooting

### Common Issues

1. **Branch numbering conflicts** - Script automatically detects highest number across remotes, locals, and specs directories
2. **Template not found** - Check `.specify/templates/` directory exists and contains required templates
3. **PowerShell execution policy** - May need: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
4. **Git remote not available** - Script falls back to local detection only

### Recovery Procedures

- Corrupted spec files: Re-run `/sp.specify` with same description
- Lost branch context: Check `SPECIFY_FEATURE` environment variable
- Template updates: Templates are versioned in `.specify/templates/`

## Integration with Claude Code

This project is specifically designed to work with Claude Code's slash command system. Each command in `.claude/commands/` maps to a specific phase in the SDD workflow, providing:

- Structured prompt templates for consistent outputs
- Automated file creation and validation
- Integration with the PHR system for complete traceability
- Quality gates and validation checks at each phase

## Extensibility

The template system is designed to be customized for specific domains while maintaining the core SDD principles. Key extension points:

- Custom templates in `.specify/templates/`
- Additional validation criteria in checklists
- Domain-specific success criteria templates
- Custom automation scripts in `.specify/scripts/`
