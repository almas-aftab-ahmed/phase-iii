# Tasks: Todo AI Chatbot (Phase 3)

**Input**: Design documents from `/specs/1-todo-ai-chatbot/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project folder structure: `backend/api/`, `backend/agents/`, `backend/mcp/`, `backend/db/`, `backend/auth/`, `frontend/`, `shared/`, `config/`
- [x] T002 [P] Create base config file: `pyproject.toml`
- [x] T003 [P] Create environment example file: `.env.example`
- [x] T004 [P] Create project README: `README.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T005 [US1] Define SQLModel database connection in `backend/db/engine.py`
- [x] T006 [P] [US1] Create SQLModel model for tasks in `backend/db/models/task.py`
- [x] T007 [P] [US1] Create SQLModel model for conversations in `backend/db/models/conversation.py`
- [x] T008 [P] [US1] Create SQLModel model for messages in `backend/db/models/message.py`
- [x] T009 [US1] Define model relationships and constraints
- [x] T010 [US6] Initialize FastAPI app in `backend/api/main.py`
- [x] T011 [US6] Implement authentication middleware in `backend/auth/middleware.py`

---

## Phase 3: User Stories 1-5 - Core Todo Management (Priority: P1)

**Goal**: Implement all core CRUD operations for todo tasks via MCP tools.

**Independent Test**: Each MCP tool can be tested independently to verify it correctly performs its database operation.

### Implementation for User Stories 1-5

- [x] T012 [US6] Initialize MCP server in `backend/mcp/server.py`
- [x] T013 [P] [US1] Implement `add_task` MCP tool in `backend/mcp/tools/add_task.py`
- [x] T014 [P] [US2] Implement `complete_task` MCP tool in `backend/mcp/tools/complete_task.py`
- [x] T015 [P] [US3] Implement `delete_task` MCP tool in `backend/mcp/tools/delete_task.py`
- [x] T016 [P] [US4] Implement `update_task` MCP tool in `backend/mcp/tools/update_task.py`
- [x] T017 [P] [US5] Implement `list_tasks` MCP tool in `backend/mcp/tools/list_tasks.py`

---

## Phase 4: User Story 6 - AI Agent & API (Priority: P1)

**Goal**: Implement the AI agent to interpret commands and the API endpoint to handle chat messages.

**Independent Test**: The `/api/chat` endpoint can be tested with sample requests to verify the agent's response and behavior.

### Implementation for User Story 6

- [x] T018 [US6] Create `TodoAgent` base class in `backend/agents/todo_agent.py`
- [x] T019 [US6] Create intent parsing module in `backend/agents/intent_parser.py`
- [x] T020 [US6] Implement conversation memory manager in `backend/agents/memory.py`
- [x] T021 [P] [US6] Create reusable agent templates in `backend/agents/templates.py`
- [x] T022 [US6] Create `/api/chat` endpoint in `backend/api/chat.py`

---

## Phase 5: Frontend Integration & Testing

**Purpose**: Connect the frontend and add tests for all layers.

- [x] T023 [P] [US6] Create ChatKit integration stub in `frontend/chatkit_adapter.ts`
- [x] T024 [P] Create MCP tool tests in `backend/tests/test_mcp_tools.py`
- [x] T025 [P] Create Agent behavior tests in `backend/tests/test_agent.py`
- [x] T026 Create End-to-end chat flow tests in `backend/tests/test_chat_api.py`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories 1-5 (Phase 3)**: Depends on Foundational.
- **User Story 6 (Phase 4)**: Depends on Foundational.
- **Frontend & Testing (Phase 5)**: Depends on all previous phases.

### Parallel Opportunities

- Within Phase 1, tasks T002, T003, and T004 can run in parallel.
- Within Phase 2, tasks T006, T007, and T008 can run in parallel.
- Within Phase 3, all MCP tool implementation tasks (T013-T017) can run in parallel.
- Within Phase 5, all testing tasks can be parallelized.
