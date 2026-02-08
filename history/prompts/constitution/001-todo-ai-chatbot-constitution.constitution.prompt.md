---
id: 001
title: Todo AI Chatbot Constitution
stage: constitution
date: 2026-02-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: unknown
command: /sp.constitution CONSTITUTION: Todo AI Chatbot (Phase 3)
OBJECTIVE:
Create an AI-powered chatbot for managing todos using natural language commands. The chatbot should use OpenAI Agents SDK for AI logic, MCP server (Official MCP SDK) for task operations, FastAPI backend, ChatKit frontend, and Neon PostgreSQL database. The system should support conversation memory, stateless MCP tools, and authentication via Better Auth.

TECH STACK:
- Frontend: OpenAI ChatKit
- Backend: Python FastAPI
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth

REQUIREMENTS:
1. Implement basic todo functionality: add, update, delete, complete, list tasks.
2. MCP tools must be stateless; persist state in database.
3. Agent handles natural language commands, maps to MCP tools.
4. FastAPI exposes POST /api/chat endpoint.
5. Reusable templates and sub-agents should be implemented for future reuse.
labels: ["constitution","initial-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - history/prompts/constitution/001-todo-ai-chatbot-constitution.constitution.prompt.md
tests:
---

## Prompt

/sp.constitution CONSTITUTION: Todo AI Chatbot (Phase 3)
OBJECTIVE:
Create an AI-powered chatbot for managing todos using natural language commands. The chatbot should use OpenAI Agents SDK for AI logic, MCP server (Official MCP SDK) for task operations, FastAPI backend, ChatKit frontend, and Neon PostgreSQL database. The system should support conversation memory, stateless MCP tools, and authentication via Better Auth.

TECH STACK:
- Frontend: OpenAI ChatKit
- Backend: Python FastAPI
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth

REQUIREMENTS:
1. Implement basic todo functionality: add, update, delete, complete, list tasks.
2. MCP tools must be stateless; persist state in database.
3. Agent handles natural language commands, maps to MCP tools.
4. FastAPI exposes POST /api/chat endpoint.
5. Reusable templates and sub-agents should be implemented for future reuse.

OUTPUT:
- Project skeleton ready for implementation via prompts
- MCP tools, agents, FastAPI endpoints, database schema, ChatKit integration

## Response snapshot

Created a Prompt History Record for the provided constitution, documenting the project's objective, tech stack, and requirements.

## Outcome

- ✅ Impact: Documented project constitution.
- 🧪 Tests: No tests run.
- 📁 Files: Created 1 file.
- 🔁 Next prompts: Proceed with project skeleton generation based on constitution.
- 🧠 Reflection: Successfully created PHR for constitution.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): none
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): none
