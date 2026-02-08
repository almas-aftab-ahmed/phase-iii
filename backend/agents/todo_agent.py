from typing import Any, Dict, List
from backend.mcp.server import mcp_server
from backend.mcp.tools.add_task import add_task_tool
from backend.mcp.tools.complete_task import complete_task_tool
from backend.mcp.tools.delete_task import delete_task_tool
from backend.mcp.tools.list_tasks import list_tasks_tool
from backend.mcp.tools.update_task import update_task_tool
from backend.agents.intent_parser import parse_intent
from backend.agents.memory import ConversationMemory
from backend.agents.templates import get_confirmation_template, get_error_template, get_clarification_template
import uuid

class TodoAgent:
    def __init__(self):
        self.memory = ConversationMemory()
        # Register MCP tools with the agent's MCP server instance
        mcp_server.register_tool("add_task", add_task_tool)
        mcp_server.register_tool("complete_task", complete_task_tool)
        mcp_server.register_tool("delete_task", delete_task_tool)
        mcp_server.register_tool("list_tasks", list_tasks_tool)
        mcp_server.register_tool("update_task", update_task_tool)

    async def handle(self, user_input: str, user_id: str) -> str:
        # Get or create conversation for the user
        conversation_id = await self.memory.get_latest_conversation(user_id)
        if not conversation_id:
            conversation_id = await self.memory.create_conversation(user_id)
        
        await self.memory.add_message(conversation_id, user_id, user_input)

        tool_name, params = await parse_intent(user_input)

        if tool_name == "add_task":
            if not params.get("task_text"):
                return get_clarification_template("What task would you like to add?")
            try:
                task_id = await mcp_server.execute_tool("add_task", user_id=user_id, task_text=params["task_text"])
                return get_confirmation_template("Task added", f"'{params['task_text']}' with ID: {task_id}")
            except Exception as e:
                return get_error_template(f"Error adding task: {e}")
        elif tool_name == "list_tasks":
            try:
                tasks = await mcp_server.execute_tool("list_tasks", user_id=user_id, status=params.get("status", "pending"))
                if tasks:
                    return "Your tasks:\n" + "\n".join([f"- {t['task_text']} (ID: {t['task_id']}) [{t['status']}]" for t in tasks])
                else:
                    return "You have no tasks."
            except Exception as e:
                return get_error_template(f"Error listing tasks: {e}")
        elif tool_name == "complete_task":
            task_id = params.get("task_id")
            if not task_id:
                # In a real scenario, this would involve more context or asking the user
                return get_clarification_template("Which task would you like to complete? Please provide the task ID.")
            try:
                success = await mcp_server.execute_tool("complete_task", task_id=task_id)
                if success:
                    return get_confirmation_template("Task completed", f"Task ID: {task_id}")
                else:
                    return get_error_template(f"Could not find or complete task ID: {task_id}")
            except Exception as e:
                return get_error_template(f"Error completing task: {e}")
        elif tool_name == "delete_task":
            task_id = params.get("task_id")
            if not task_id:
                return get_clarification_template("Which task would you like to delete? Please provide the task ID.")
            try:
                success = await mcp_server.execute_tool("delete_task", task_id=task_id)
                if success:
                    return get_confirmation_template("Task deleted", f"Task ID: {task_id}")
                else:
                    return get_error_template(f"Could not find or delete task ID: {task_id}")
            except Exception as e:
                return get_error_template(f"Error deleting task: {e}")
        elif tool_name == "update_task":
            task_id = params.get("task_id")
            new_text = params.get("new_text")
            if not task_id or not new_text:
                return get_clarification_template("Which task would you like to update and what is the new text? (e.g., 'update task ABC to buy milk')")
            try:
                success = await mcp_server.execute_tool("update_task", task_id=task_id, new_text=new_text)
                if success:
                    return get_confirmation_template("Task updated", f"Task ID: {task_id} to '{new_text}'")
                else:
                    return get_error_template(f"Could not find or update task ID: {task_id}")
            except Exception as e:
                return get_error_template(f"Error updating task: {e}")
        else:
            return f"I'm not sure how to handle '{user_input}'. Please try rephrasing."

# Initialize the TodoAgent
todo_agent = TodoAgent()
