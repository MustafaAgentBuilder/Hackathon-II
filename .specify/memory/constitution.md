# Evolution of Todo Constitution

## Core Principles

### I. Test-First AI-Driven Development (NON-NEGOTIABLE)
**TDD is our foundation - Tests exist before implementation**
- Claude Code generates tests from specification acceptance criteria FIRST
- Tests MUST FAIL before any implementation (Red phase)
- Claude Code implements to make tests PASS (Green phase)
- Claude Code refactors to clean, optimal code (Refactor phase)
- No implementation without failing tests - this is sacred
- Every feature MUST have automated test coverage before deployment

### II. Spec-Driven Architecture (NO EXCEPTIONS)
**Specifications are law - Code is merely implementation**
- Every feature starts with detailed specification, never code
- Specifications describe WHAT and WHY, never HOW
- Claude Code generates ALL code from specifications only
- Humans refine specifications, Claude Code refines implementations
- If code is wrong, specification is incomplete - fix spec first
- Zero manual coding allowed - Claude Code is the only implementation engine

### III. Evolutionary Progression (EVOLVE, NEVER REWRITE)
**Each phase builds upon previous - No rewrites allowed**
- Phase I console code must still exist and function in Phase V
- Each phase adds capabilities, never replaces previous work
- Architecture evolves but maintains backward compatibility
- Data models extend, don't replace - migrations required
- API versions increase but old endpoints remain functional
- All code from all phases must coexist in final system

### IV. Cloud-Native From Console (THINK BIG, START SMALL)
**Every decision considers eventual scale and deployment**
- Console app designed with patterns that translate to microservices
- Data structures designed for distributed systems from day one
- Every component containerizable from Phase I
- Security patterns established early, enhanced progressively
- Monitoring and observability built-in from console phase
- Performance budgets defined for simple and complex deployments

### V. AI-Native Workforce (HUMANS ARCHITECT, AI IMPLEMENTS)
**Clear separation of concerns between human and AI responsibilities**
- Humans: Write specifications, define requirements, set quality standards
- Claude Code: Generate implementations, write tests, optimize performance
- Humans: Review outputs, refine specifications, approve deployments
- Claude Code: Handle boilerplate, repetitive tasks, technical details
- Humans: Focus on user experience, business logic, architectural decisions
- Claude Code: Ensure code quality, test coverage, documentation completeness

## Phase-Specific Constraints

### Phase I: Console Foundation (100 Points)
- Python 3.13+ with UV package manager mandatory
- In-memory data structures designed for future persistence
- Clean architecture patterns for web API migration
- Command-line interface patterns for future chatbot migration
- All operations logged for future monitoring integration
- Performance metrics collected even for console operations

### Phase II: Web Transformation (150 Points)
- Next.js 16+ frontend with App Router architecture
- FastAPI backend with SQLModel ORM for Neon PostgreSQL
- Better Auth with JWT tokens for stateless authentication
- All Phase I functionality must work via API
- Responsive design patterns for mobile compatibility
- Database migrations from Phase I in-memory structures

### Phase III: AI Conversational Interface (200 Points)
- OpenAI ChatKit for drop-in chatbot UI
- OpenAI Agents SDK for AI logic and natural language understanding
- MCP server exposing all Phase I & II operations as tools
- Stateless chat endpoint with database persistence for conversations
- All Phase I & II functionality accessible via natural language
- Error handling and graceful degradation when AI understanding fails

### Phase IV: Kubernetes Native (250 Points)
- Docker containerization of all previous phases
- Minikube local deployment with Helm charts
- kubectl-ai and kagent for AI-assisted Kubernetes operations
- All functionality working in containerized environment
- Resource limits and health checks for all services
- Zero-downtime deployment capabilities

### Phase V: Distributed Cloud Architecture (300 Points)
- Event-driven architecture with Kafka/Redpanda
- Dapr runtime for distributed application patterns
- DigitalOcean Kubernetes or equivalent cloud deployment
- All advanced features (recurring tasks, reminders, priorities)
- Full CI/CD pipeline with automated testing and deployment
- Monitoring, logging, and observability at production scale

## Quality Gates and Validation

### Specification Quality Standards
- Maximum 3 [NEEDS CLARIFICATION] markers per specification
- All requirements must have measurable acceptance criteria
- No implementation details allowed in specifications
- Every user story must have clear business value
- Specifications validated by stakeholders before implementation

### Code Quality Standards
- 100% test coverage for all Claude Code generated implementations
- All tests must pass before any code merge
- Performance budgets defined and met for each phase
- Security scanning and vulnerability assessment mandatory
- Code review focused on specification compliance, not style
- Documentation automatically generated from specifications

### Deployment Standards
- Every phase must be independently deployable
- Database migrations must be reversible
- All deployments must include rollback procedures
- Monitoring and alerting configured for each phase
- Load testing requirements defined and met
- Disaster recovery procedures documented and tested

## Technology Stack Constraints

### Mandated Technologies
- **AI Development**: Claude Code only (no manual coding)
- **Package Management**: UV for Python, npm for Node.js
- **Frontend**: Next.js 16+ with App Router
- **Backend**: FastAPI with SQLModel ORM
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **AI Services**: OpenAI ChatKit, OpenAI Agents SDK, MCP SDK
- **Containerization**: Docker with multi-stage builds
- **Orchestration**: Kubernetes with Helm
- **AI DevOps**: kubectl-ai, kagent, Docker AI (Gordon)
- **Event Streaming**: Kafka/Redpanda
- **Runtime**: Dapr for distributed patterns

### Forbidden Practices
- Manual coding of business logic
- Hardcoded credentials or configuration
- Skipping test phases or reducing test coverage
- Rewriting previous phase code instead of evolving
- Direct database modifications without migrations
- Deploying without automated testing and validation

## Success Metrics and Evaluation

### Phase Completion Criteria
- All functionality from specification working and tested
- Performance benchmarks met for current phase
- Code quality standards maintained (coverage, security, style)
- Documentation complete and accurate
- Previous phase functionality still operational
- Deployment procedures tested and documented

### Bonus Opportunities (+600 Points)
- **Reusable Intelligence (+200)**: Create Claude Code Subagents and Agent Skills that can be reused across phases
- **Cloud-Native Blueprints (+200)**: Generate deployment blueprints via Agent Skills for automated infrastructure
- **Multi-language Support (+100)**: Urdu language support in chatbot interface
- **Voice Commands (+200)**: Voice input capabilities for todo management

### Learning Outcomes Assessment
- Demonstration of AI-first development methodology
- Understanding of cloud-native architecture principles
- Mastery of Spec-Driven Development workflow
- Ability to evolve simple applications to distributed systems
- Proficiency in AI-assisted DevOps and operations

## Governance

### Constitution Supremacy
This constitution supersedes all other practices, guidelines, and decisions. Any conflict between this constitution and other documentation must be resolved in favor of this constitution.

### Amendment Process
- Amendments require documentation of the problem or limitation
- Proposed amendments must be justified with specific examples
- Amendments require approval from project lead and documentation of impact
- All amendments must be backward compatible or include migration plan
- Amendments versioned and dated with clear change logs

### Compliance Enforcement
- All pull requests must verify constitution compliance
- Automated checks must validate rule adherence
- Non-compliant code cannot be merged regardless of functionality
- Complexity must be justified with reference to constitution principles
- Violations must be documented and corrected before progression

### Responsibilities and Accountability
- **Project Lead**: Ensures constitution compliance and adjudicates violations
- **Developers**: Follow constitution principles and raise questions about ambiguities
- **Claude Code**: Generates code compliant with constitutional constraints
- **Reviewers**: Validate compliance before approving changes
- **Operations**: Ensure deployments follow constitutional requirements

**Version**: 1.0.0 | **Ratified**: December 9, 2025 | **Last Amended**: December 9, 2025