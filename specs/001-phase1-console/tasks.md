---

description: "Task list for Phase 1 Console Todo Application implementation"
---

# Tasks: Phase 1 Console Todo Application

**Input**: Design documents from `/specs/001-phase1-console/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: REQUIRED - TDD approach mandated by Evolution of Todo Constitution. Tests MUST be written and FAIL before implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, etc.)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow implementation plan structure from plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan (src/, tests/, subdirectories)
- [ ] T002 [P] Initialize Python 3.13+ project with UV package manager (pyproject.toml)
- [ ] T003 [P] Configure pytest with 100% coverage requirement and TDD settings (pytest.ini, conftest.py)
- [ ] T004 [P] Create custom exception classes for application error handling (src/lib/exceptions.py)
- [ ] T005 [P] Initialize git repository with proper .gitignore for Python project

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Implement core Task entity with all required attributes and methods (src/models/task.py)
- [ ] T007 [P] Implement TaskList collection manager with sequential ID management (src/models/task_list.py)
- [ ] T008 [P] Create CommandParser for CLI argument parsing and validation (src/services/command_parser.py)
- [ ] T009 [P] Create DisplayService for formatted output with unicode checkmarks (src/services/display_service.py)
- [ ] T010 Create main application entry point with argparse setup (src/main.py)
- [ ] T011 [P] Configure pytest fixtures for Task and TaskList test isolation (tests/conftest.py)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to quickly add new tasks to their todo list

**Independent Test**: Can be fully tested by creating tasks via command line and verifying they appear in the task list. Delivers immediate value by allowing users to capture tasks.

### Tests for User Story 1 (TDD REQUIRED - MUST FAIL FIRST) ⚠️

> **NOTE**: Write these tests FIRST, ensure they FAIL before implementation

- [ ] T012 [P] [US1] Create failing tests for add-task command with title only in tests/integration/test_us1_create_task.py
- [ ] T013 [P] [US1] Create failing tests for add-task command with title and description in tests/integration/test_us1_create_task.py
- [ ] T014 [P] [US1] Create failing tests for sequential ID assignment across multiple tasks in tests/integration/test_us1_create_task.py
- [ ] T015 [P] [US1] Create failing tests for empty title validation in tests/unit/test_command_parser.py

### Implementation for User Story 1

- [ ] T016 [P] [US1] Implement TaskService.add_task() method with validation logic (src/services/task_service.py)
- [ ] T017 [US1] Create add-task command handler in CLI interface (src/cli/commands.py)
- [ ] T018 [US1] Integrate add-task command with main application entry point (src/main.py)
- [ ] T019 [US1] Add error handling for invalid task titles and descriptions
- [ ] T020 [US1] Ensure all tests for US1 now pass (pytest tests/integration/test_us1_create_task.py)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to see all their current tasks in one view

**Independent Test**: Can be tested by creating multiple tasks and running list command to verify all tasks appear with correct status indicators.

### Tests for User Story 2 (TDD REQUIRED - MUST FAIL FIRST) ⚠️

- [ ] T021 [P] [US2] Create failing tests for list-tasks command with multiple tasks in tests/integration/test_us2_view_tasks.py
- [ ] T022 [P] [US2] Create failing tests for empty task list display in tests/integration/test_us2_view_tasks.py
- [ ] T023 [P] [US2] Create failing tests for status indicators (☐/☑) in tests/unit/test_display_service.py
- [ ] T024 [P] [US2] Create failing tests for description truncation (50 chars max) in tests/unit/test_display_service.py

### Implementation for User Story 2

- [ ] T025 [P] [US2] Implement DisplayService.format_task_list() method with unicode indicators (src/services/display_service.py)
- [ ] T026 [US2] Implement DisplayService.truncate_description() method for readability (src/services/display_service.py)
- [ ] T027 [US2] Create list-tasks command handler in CLI interface (src/cli/commands.py)
- [ ] T028 [US2] Integrate list-tasks command with main application entry point (src/main.py)
- [ ] T029 [US2] Add empty list handling with friendly message
- [ ] T030 [US2] Ensure all tests for US2 now pass (pytest tests/integration/test_us2_view_tasks.py)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P1) 🎯 MVP

**Goal**: Enable users to mark tasks as complete to track progress

**Independent Test**: Can be tested by creating a task, marking it complete, and verifying the status changes in list view.

### Tests for User Story 3 (TDD REQUIRED - MUST FAIL FIRST) ⚠️

- [ ] T031 [P] [US3] Create failing tests for complete-task command with valid ID in tests/integration/test_us3_complete_task.py
- [ ] T032 [P] [US3] Create failing tests for complete-task with non-existent ID in tests/integration/test_us3_complete_task.py
- [ ] T033 [P] [US3] Create failing tests for status change visualization in list display in tests/integration/test_us3_complete_task.py
- [ ] T034 [P] [US3] Create failing tests for invalid ID format handling in tests/unit/test_command_parser.py

### Implementation for User Story 3

- [ ] T035 [P] [US3] Implement TaskService.complete_task() method (src/services/task_service.py)
- [ ] T036 [US3] Create complete-task command handler in CLI interface (src/cli/commands.py)
- [ ] T037 [US3] Integrate complete-task command with main application entry point (src/main.py)
- [ ] T038 [US3] Add task completion timestamp updates
- [ ] T039 [US3] Ensure all tests for US3 now pass (pytest tests/integration/test_us3_complete_task.py)

**Checkpoint**: All P1 user stories should now be fully functional and independently testable

---

## Phase 6: User Story 4 - Update Existing Task (Priority: P2)

**Goal**: Enable users to modify existing task details to keep todo list accurate

**Independent Test**: Can be tested by creating a task, updating it, and verifying the changes appear correctly in the task list.

### Tests for User Story 4 (TDD REQUIRED - MUST FAIL FIRST) ⚠️

- [ ] T040 [P] [US4] Create failing tests for update-task command with valid ID and new title in tests/integration/test_us4_update_task.py
- [ ] T041 [P] [US4] Create failing tests for update-task with non-existent ID in tests/integration/test_us4_update_task.py
- [ ] T042 [P] [US4] Create failing tests for long title handling and truncation in tests/integration/test_us4_update_task.py
- [ ] T043 [P] [US4] Create failing tests for empty new title validation in tests/unit/test_command_parser.py

### Implementation for User Story 4

- [ ] T044 [P] [US4] Implement TaskService.update_task() method (src/services/task_service.py)
- [ ] T045 [US4] Create update-task command handler in CLI interface (src/cli/commands.py)
- [ ] T046 [US4] Integrate update-task command with main application entry point (src/main.py)
- [ ] T047 [US4] Add task update timestamp handling
- [ ] T048 [US4] Ensure all tests for US4 now pass (pytest tests/integration/test_us4_update_task.py)

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Enable users to remove irrelevant tasks to keep list clean and manageable

**Independent Test**: Can be tested by creating tasks, deleting one, and verifying it no longer appears in the list.

### Tests for User Story 5 (TDD REQUIRED - MUST FAIL FIRST) ⚠️

- [ ] T049 [P] [US5] Create failing tests for delete-task command with valid ID in tests/integration/test_us5_delete_task.py
- [ ] T050 [P] [US5] Create failing tests for delete-task with non-existent ID in tests/integration/test_us5_delete_task.py
- [ ] T051 [P] [US5] Create failing tests for sequential ID preservation after deletion in tests/integration/test_us5_delete_task.py
- [ ] T052 [P] [US5] Create failing tests for invalid ID format handling in tests/unit/test_command_parser.py

### Implementation for User Story 5

- [ ] T053 [P] [US5] Implement TaskService.delete_task() method (src/services/task_service.py)
- [ ] T054 [US5] Create delete-task command handler in CLI interface (src/cli/commands.py)
- [ ] T055 [US5] Integrate delete-task command with main application entry point (src/main.py)
- [ ] T056 [US5] Ensure all tests for US5 now pass (pytest tests/integration/test_us5_delete_task.py)

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and ensure production readiness

- [ ] T057 [P] Create comprehensive unit tests for all models (tests/unit/test_task.py, tests/unit/test_task_list.py)
- [ ] T058 [P] Create unit tests for all services (tests/unit/test_command_parser.py, tests/unit/test_task_service.py, tests/unit/test_display_service.py)
- [ ] T059 [P] Create end-to-end integration tests for complete user workflows (tests/integration/test_end_to_end.py)
- [ ] T060 [P] Create CLI workflow tests (tests/integration/test_cli_workflows.py)
- [ ] T061 [P] Add performance tests for 1000+ task operations (tests/integration/test_performance.py)
- [ ] T062 [P] Add cross-platform compatibility tests (tests/integration/test_platform_compatibility.py)
- [ ] T063 [P] Create edge case tests for all input validation scenarios (tests/unit/test_edge_cases.py)
- [ ] T064 [P] Optimize code for performance targets (<3s task creation, <100ms list display)
- [ ] T065 [P] Add comprehensive error handling with user-friendly messages
- [ ] T066 [P] Ensure 100% test coverage across all modules (pytest --cov=src --cov-report=html)
- [ ] T067 [P] Add performance monitoring and metrics collection
- [ ] T068 Create project README with setup instructions and usage examples
- [ ] T069 [P] Validate quickstart.md examples work with implemented application
- [ ] T070 [P] Run final integration test suite and ensure all tests pass

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed) or sequentially in priority order (P1 → P2)
  - Each story requires TDD: Tests must FAIL before implementation
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - Depends on US1 for task creation
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for task creation
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for task creation

### Within Each User Story (TDD Approach)

- **Tests MUST be written and FAIL before implementation** (Constitution requirement)
- Test creation → Model implementation → Service implementation → CLI integration
- All tests must pass before moving to next implementation task
- Story complete when all tests pass and acceptance criteria met

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Test creation tasks within each user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members (after Foundational phase)
- Polish phase tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1 Implementation

```bash
# Phase 1: Create all failing tests for User Story 1 (ensure they FAIL):
Task: "Create failing tests for add-task command with title only in tests/integration/test_us1_create_task.py"
Task: "Create failing tests for add-task command with title and description in tests/integration/test_us1_create_task.py"
Task: "Create failing tests for sequential ID assignment across multiple tasks in tests/integration/test_us1_create_task.py"
Task: "Create failing tests for empty title validation in tests/unit/test_command_parser.py"

# Phase 2: Implement all components for User Story 1:
Task: "Implement TaskService.add_task() method with validation logic in src/services/task_service.py"
Task: "Create add-task command handler in CLI interface in src/cli/commands.py"
Task: "Integrate add-task command with main application entry point in src/main.py"

# Phase 3: Add error handling and integration
Task: "Add error handling for invalid task titles and descriptions"
Task: "Ensure all tests for US1 now pass"
```

---

## Implementation Strategy

### MVP First (User Stories 1-3 Only - All P1 Priority)

1. **Complete Phase 1**: Setup project structure and dependencies
2. **Complete Phase 2**: Foundational infrastructure (BLOCKS all stories)
3. **Complete Phase 3**: User Story 1 (Create Task) with TDD approach
4. **Complete Phase 4**: User Story 2 (View Tasks) with TDD approach
5. **Complete Phase 5**: User Story 3 (Complete Task) with TDD approach
6. **STOP and VALIDATE**: Test all P1 stories independently → Deploy/Demo (MVP!)

### Incremental Delivery (Complete All Stories)

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Validate
3. Add User Story 2 → Test independently → Validate
4. Add User Story 3 → Test independently → Validate
5. Add User Story 4 → Test independently → Validate
6. Add User Story 5 → Test independently → Validate
7. Complete Polish phase → Production ready
8. Each story adds value without breaking previous stories

### Parallel Team Strategy (Multiple Developers)

With multiple developers:

1. **Team completes Setup + Foundational together** (Critical path)
2. **Once Foundational is done**:
   - **Developer A**: User Story 1 (Create Task)
   - **Developer B**: User Story 2 (View Tasks)
   - **Developer C**: User Story 3 (Complete Task)
3. **After P1 stories complete**:
   - **Developer A**: User Story 4 (Update Task)
   - **Developer B**: User Story 5 (Delete Task)
   - **Developer C**: Begin Polish phase tasks
4. Stories complete and integrate independently with TDD validation

---

## Notes

- **TDD is NON-NEGOTIABLE** per Evolution of Todo Constitution - Tests MUST be written FIRST and must FAIL before implementation
- **[P] tasks** = different files, no dependencies on incomplete tasks
- **[Story] label** maps task to specific user story for traceability
- **Each user story** should be independently completable and testable
- **Verify tests fail before implementing** - This is sacred per Constitution
- **Commit after each task or logical group** for proper version control
- **Stop at any checkpoint** to validate story independently
- **100% test coverage required** before deployment consideration
- **All code must be generated by Claude Code** - No manual coding allowed per Constitution

## Quality Gates

### Per Evolution of Todo Constitution

- **Test Coverage**: 100% mandatory before any deployment
- **TDD Compliance**: Tests must FAIL before implementation (Red-Green-Refactor)
- **Spec-Driven**: All code generated from specifications, no manual coding
- **Performance**: Must meet targets (<3s task creation, <100ms list display)
- **Evolution Ready**: Code must be compatible with future phases (II-V)

### Success Criteria Validation

- **SC-001**: Task creation under 3 seconds (validated in performance tests)
- **SC-002**: List display under 100ms for 1000 tasks
- **SC-011**: 100% test coverage through TDD approach
- **SC-012**: Clean architecture patterns followed
- **SC-014**: Command response time under 50ms for operations