# This file will contain reusable templates for agent responses and behavior.
# Examples might include:
# - Confirmation messages: "Task added successfully!"
# - Clarification prompts: "Which task did you mean?"
# - Error messages: "I couldn't complete that action."
# - CRUD operation prompts (e.g., "What is the new text for the task?")

def get_confirmation_template(action: str, details: str) -> str:
    return f"Confirmed: {action} {details}."

def get_clarification_template(question: str) -> str:
    return f"Could you please clarify: {question}"

def get_error_template(error_message: str) -> str:
    return f"Oops, something went wrong: {error_message}"

# Example of a structured template for LLM prompting (if using a system like OpenAI)
def get_llm_tool_prompt_template(tool_name: str, parameters: dict) -> str:
    return f"""
You are an AI assistant designed to help users manage their todo list.
The user wants to use the tool '{tool_name}' with the following parameters: {parameters}.
Please generate a natural language response confirming the action or asking for missing information.
"""
