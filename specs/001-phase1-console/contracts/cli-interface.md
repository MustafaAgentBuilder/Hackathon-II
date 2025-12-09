# CLI Interface Contract: Phase 1 Console Todo Application

**Date**: December 9, 2025
**Purpose**: Define command-line interface specifications for Phase 1
**Status**: Complete

## Command Interface Specification

### Application Entry Point
```bash
python src/main.py [command] [arguments...]
```

### Core Commands

#### 1. Add Task
**Command**: `add-task <title> [description]`

**Arguments**:
- `title` (required): String, 1-200 characters, supports spaces with quotes
- `description` (optional): String, max 1000 characters, supports spaces with quotes

**Success Response**: `"Task #<id> added: <title>"`
**Error Responses**:
- Empty title: `"Error: Task title cannot be empty"`
- Title too long: `"Error: Task title must be 200 characters or less"`

**Examples**:
```bash
python src/main.py add-task "Buy groceries"
# Output: Task #1 added: Buy groceries

python src/main.py add-task "Call mom" "Discuss holiday plans"
# Output: Task #2 added: Call mom

python src/main.py add-task ""
# Output: Error: Task title cannot be empty
```

#### 2. List Tasks
**Command**: `list-tasks`

**Arguments**: None

**Success Output**: Formatted list with status indicators
- `☐` for incomplete tasks
- `☑` for completed tasks
- Format: `<status> <id>. <title> [- <description truncated>]`

**Special Cases**:
- Empty list: `"No tasks yet. Add your first task!"`

**Examples**:
```bash
python src/main.py list-tasks
# Output:
# ☐ 1. Buy groceries
# ☐ 2. Call mom - Discuss holiday plans
# ☑ 3. Review project proposal

python src/main.py list-tasks
# (when no tasks exist)
# Output: No tasks yet. Add your first task!
```

#### 3. Complete Task
**Command**: `complete-task <task_id>`

**Arguments**:
- `task_id` (required): Positive integer

**Success Response**: `"Task #<id> marked complete: <title>"`
**Error Responses**:
- Invalid ID format: `"Error: Task ID must be a positive number"`
- Task not found: `"Task #<id> not found"`

**Examples**:
```bash
python src/main.py complete-task 1
# Output: Task #1 marked complete: Buy groceries

python src/main.py complete-task 99
# Output: Task #99 not found

python src/main.py complete-task abc
# Output: Error: Task ID must be a positive number
```

#### 4. Update Task
**Command**: `update-task <task_id> <new_title>`

**Arguments**:
- `task_id` (required): Positive integer
- `new_title` (required): String, 1-200 characters, supports spaces with quotes

**Success Response**: `"Task #<id> updated: <new_title>"`
**Error Responses**:
- Invalid ID format: `"Error: Task ID must be a positive number"`
- Task not found: `"Task #<id> not found"`
- Empty title: `"Error: Task title cannot be empty"`
- Title too long: `"Error: Task title must be 200 characters or less"`

**Examples**:
```bash
python src/main.py update-task 2 "Call mom about holidays"
# Output: Task #2 updated: Call mom about holidays

python src/main.py update-task 99 "Invalid task"
# Output: Task #99 not found
```

#### 5. Delete Task
**Command**: `delete-task <task_id>`

**Arguments**:
- `task_id` (required): Positive integer

**Success Response**: `"Task #<id> deleted: <title>"`
**Error Responses**:
- Invalid ID format: `"Error: Task ID must be a positive number"`
- Task not found: `"Task #<id> not found"`

**Examples**:
```bash
python src/main.py delete-task 3
# Output: Task #3 deleted: Review project proposal

python src/main.py delete-task 99
# Output: Task #99 not found
```

## Input Validation Rules

### Task ID Validation
- **Type**: Positive integer
- **Minimum**: 1
- **Maximum**: No limit (practically bounded by task count)
- **Format**: Decimal digits only

### Task Title Validation
- **Required**: Must not be empty after trimming
- **Length**: 1-200 characters
- **Characters**: Unicode supported
- **Trimming**: Leading/trailing whitespace removed
- **Normalization**: Internal whitespace preserved

### Task Description Validation
- **Optional**: Can be empty string
- **Length**: Maximum 1000 characters
- **Characters**: Unicode supported
- **Trimming**: Leading/trailing whitespace removed

## Output Formatting Standards

### Success Message Format
- **Pattern**: `<action> #<id>: <title>`
- **Examples**:
  - `"Task #1 added: Buy groceries"`
  - `"Task #2 updated: Call mom"`
  - `"Task #3 deleted: Review project proposal"`

### Error Message Format
- **Pattern**: `"Error: <description>"`
- **Examples**:
  - `"Error: Task title cannot be empty"`
  - `"Error: Task #99 not found"`
  - `"Error: Task ID must be a positive number"`

### Task List Display Format
- **Status Indicators**: Unicode checkmarks (☐, ☑)
- **Line Format**: `<status> <id>. <title> [- <description>]`
- **Description Truncation**: 50 characters max with "..." suffix
- **Spacing**: Single space between elements
- **Order**: Sequential by task ID

## Error Handling Specifications

### Error Categories

#### 1. Validation Errors
Triggered by invalid input parameters
- Return appropriate error message
- Exit with non-zero status code
- No state changes occur

#### 2. Business Logic Errors
Triggered by valid but impossible operations
- Return informative error message
- Exit with non-zero status code
- No state changes occur

#### 3. System Errors
Unexpected failures (memory, filesystem, etc.)
- Return generic error message
- Exit with non-zero status code
- Preserve application state where possible

### Error Recovery
- **Graceful Degradation**: Continue operations when possible
- **State Consistency**: Never leave application in inconsistent state
- **User Guidance**: Provide actionable error messages

## Performance Requirements

### Response Time Targets
- **Command Parsing**: <10ms
- **Task Operations**: <50ms
- **List Generation**: <100ms for 1000 tasks
- **Total Execution**: <3s including user input

### Memory Constraints
- **Base Application**: <10MB
- **Per Task**: ~1KB
- **Phase I Target**: <20MB for 1000 tasks

### Scalability Considerations
- **Linear Scaling**: Performance scales linearly with task count
- **Memory Usage**: Predictable and bounded
- **Response Time**: Consistent regardless of data size

## Testing Scenarios

### Positive Test Cases
- All commands with valid inputs
- Edge cases (boundary values)
- Unicode characters and special text
- Large number of tasks

### Negative Test Cases
- Invalid command formats
- Out-of-range values
- Empty or malformed inputs
- Non-existent task IDs

### Integration Test Scenarios
- Complete user workflows
- Error recovery scenarios
- Performance testing with data volume
- Cross-platform compatibility

## Evolution Considerations

### Phase II Migration
- **Command Structure**: Compatible with HTTP endpoint patterns
- **Data Format**: Ready for JSON serialization
- **Error Handling**: Consistent with web API standards

### Phase III Integration
- **Natural Language**: Commands translate to AI interactions
- **State Management**: Consistent across interfaces
- **User Experience**: Seamless CLI to chatbot transition

### Phase IV/V Scaling
- **Performance**: Foundation for distributed operations
- **Monitoring**: Command logging and metrics ready
- **Deployment**: CLI operations containerizable