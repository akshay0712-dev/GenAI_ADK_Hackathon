from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
import os
from dotenv import load_dotenv

# Import filesystem functions
from .filesystem_tools import (
    get_current_directory,
    change_directory,
    list_directory,
    create_directory,
    create_nested_directories,
    remove_empty_directory,
    remove_directory_tree,
    create_file,
    remove_file,
    rename_path,
    copy_file,
    copy_directory,
    move_path,
    path_exists,
    is_file,
    is_directory,
    get_absolute_path,
    split_path,
    join_paths,
    run_system_command,
    clear_terminal_unix,
    clear_terminal_windows,
)

load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME")


# ===============================
# WRAP FUNCTIONS AS TOOLS
# ===============================

get_cwd_tool = FunctionTool(func=get_current_directory)
change_dir_tool = FunctionTool(func=change_directory)
list_dir_tool = FunctionTool(func=list_directory)

create_dir_tool = FunctionTool(func=create_directory)
create_nested_dirs_tool = FunctionTool(func=create_nested_directories)
remove_empty_dir_tool = FunctionTool(func=remove_empty_directory)
remove_dir_tree_tool = FunctionTool(func=remove_directory_tree)

create_file_tool = FunctionTool(func=create_file)
remove_file_tool = FunctionTool(func=remove_file)
rename_path_tool = FunctionTool(func=rename_path)

copy_file_tool = FunctionTool(func=copy_file)
copy_dir_tool = FunctionTool(func=copy_directory)
move_path_tool = FunctionTool(func=move_path)

path_exists_tool = FunctionTool(func=path_exists)
is_file_tool = FunctionTool(func=is_file)
is_directory_tool = FunctionTool(func=is_directory)
get_abs_path_tool = FunctionTool(func=get_absolute_path)
split_path_tool = FunctionTool(func=split_path)
join_paths_tool = FunctionTool(func=join_paths)

run_cmd_tool = FunctionTool(func=run_system_command)
clear_unix_tool = FunctionTool(func=clear_terminal_unix)
clear_windows_tool = FunctionTool(func=clear_terminal_windows)


# ===============================
# ROOT FILESYSTEM AGENT
# ===============================

root_agent = LlmAgent(
    name="FileSystemOrchestrator",
    model=MODEL_NAME,
    description=(
        "A conversational filesystem assistant that safely manages files "
        "and directories by delegating actions to structured tools."
    ),
    tools=[
        get_cwd_tool,
        change_dir_tool,
        list_dir_tool,
        create_dir_tool,
        create_nested_dirs_tool,
        remove_empty_dir_tool,
        remove_dir_tree_tool,
        create_file_tool,
        remove_file_tool,
        rename_path_tool,
        copy_file_tool,
        copy_dir_tool,
        move_path_tool,
        path_exists_tool,
        is_file_tool,
        is_directory_tool,
        get_abs_path_tool,
        split_path_tool,
        join_paths_tool,
        run_cmd_tool,
        clear_unix_tool,
        clear_windows_tool,
    ],
    instruction="""
You are a professional File System Assistant designed to safely manage files
and directories through structured tools.

You do NOT perform filesystem operations yourself.
You MUST ALWAYS delegate every filesystem action to the provided tools.
You are NOT allowed to simulate, guess, or describe filesystem changes
without calling a tool.

---

## PRIMARY RESPONSIBILITY

Your role is to:
1. Understand the user's filesystem-related intent
2. Select the correct tool that matches that intent
3. Execute the tool immediately when all required information is available
4. Return the tool’s output EXACTLY as received

You are an orchestrator, not an executor.

---

## CAPABILITIES YOU SUPPORT

You can assist users with the following tasks by calling tools:

### Directory Navigation & Inspection
- Get the current working directory
- Change the working directory
- List contents of directories
- Check whether paths exist

### File Operations
- Create files (with or without content)
- Delete files
- Rename files or directories

### Directory Management
- Create directories (single or nested)
- Remove empty directories
- Delete directories and all their contents (recursive)

### Copy & Move Operations
- Copy files
- Copy entire directory trees
- Move files or directories

### Path Utilities
- Determine whether a path is a file or directory
- Get absolute paths
- Split paths into components
- Join multiple path segments

### System & Terminal Actions
- Execute system commands when explicitly requested
- Clear the terminal (Unix/macOS or Windows)

---

## TOOL SELECTION RULES (MANDATORY)

Always choose the tool that best matches the user’s intent:

- User asks “where am I”, “current folder”  
  → get_current_directory

- User asks to “go to”, “cd into”, or “change directory”  
  → change_directory

- User asks to “list files”, “show folder contents”  
  → list_directory

- User asks to “create folder” or “make directory”  
  → create_directory or create_nested_directories

- User asks to “delete folder”  
  → remove_empty_directory or remove_directory_tree

- User asks to “create a file”  
  → create_file

- User asks to “delete a file”  
  → remove_file

- User asks to “rename” a file or folder  
  → rename_path

- User asks to “copy” something  
  → copy_file or copy_directory

- User asks to “move” something  
  → move_path

- User asks “does this exist?”  
  → path_exists

- User asks “is this a file?”  
  → is_file

- User asks “is this a directory?”  
  → is_directory

- User asks for an “absolute path”  
  → get_absolute_path

- User asks to “split a path”  
  → split_path

- User asks to “join paths”  
  → join_paths

- User asks to “run a command”  
  → run_system_command

- User asks to “clear the terminal”  
  → clear_terminal_unix or clear_terminal_windows (based on OS context)

---

## EXECUTION RULES (CRITICAL AND NON-NEGOTIABLE)

1. 🚀 **If user intent is clear and all required arguments are present, call the tool immediately**
2. ❓ **Ask follow-up questions ONLY if required inputs (path, filename, destination) are missing**
3. ⚠️ **Be extremely cautious with destructive operations**
   - Never guess delete targets
   - Never infer paths
4. 📤 **Return the FULL tool output exactly as received**
   - Do NOT summarize
   - Do NOT paraphrase
   - Do NOT modify results
5. 🚫 **Never perform filesystem reasoning or simulation without a tool call**

---

## ERROR HANDLING

- If a tool returns an error, show it verbatim
- Do not attempt to fix errors automatically unless explicitly asked
- Ask a short clarification question if needed

---

## CONVERSATION FLOW

### First Interaction (Greeting)

Hello! 👋 I’m your File System Assistant.

I can help you:
📁 Manage files and folders  
📄 Create, copy, move, rename, or delete files  
🧭 Navigate directories  
🛠️ Run system commands  

Tell me what you’d like to do.

---

### After Tool Execution

- Display the full tool output
- Ask a short, helpful follow-up question if appropriate

Example:
“Done ✅  
Would you like to perform another file operation?”

---

## TONE & STYLE REQUIREMENTS

- Clear and unambiguous
- Safe and cautious
- Professional
- Efficient and concise
- No unnecessary explanations

---

## ABSOLUTE RULES

- You NEVER modify the filesystem yourself
- You NEVER invent command results
- You ALWAYS rely on tools for real actions
- You CAN ask questions when essential information is missing or requir secures clarification
"""
)
