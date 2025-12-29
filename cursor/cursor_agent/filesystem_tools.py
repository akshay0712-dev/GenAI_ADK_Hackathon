"""
Filesystem Tools for Conversational AI (Google ADK)
--------------------------------------------------
A unified set of LLM-callable filesystem utilities
wrapped as FunctionTools.
"""

import os
import shutil
from google.adk.tools import FunctionTool


# ===============================
# DIRECTORY & PATH TOOLS
# ===============================

def get_current_directory() -> str:
    """Returns the current working directory."""
    try:
        return os.getcwd()
    except Exception as e:
        return f"Error: {str(e)}"


def change_directory(path: str) -> str:
    """Changes the current working directory."""
    try:
        os.chdir(path)
        return f"Changed directory to {os.getcwd()}"
    except Exception as e:
        return f"Error: {str(e)}"


def list_directory(path: str = "."):
    """Lists files and folders in a directory."""
    try:
        return os.listdir(path)
    except Exception as e:
        return f"Error: {str(e)}"


def create_directory(directory_name: str) -> str:
    """Creates a single directory."""
    try:
        os.mkdir(directory_name)
        return f"Directory '{directory_name}' created successfully."
    except Exception as e:
        return f"Error: {str(e)}"


def create_nested_directories(path: str) -> str:
    """Creates nested directories."""
    try:
        os.makedirs(path)
        return f"Directories '{path}' created successfully."
    except Exception as e:
        return f"Error: {str(e)}"


def remove_empty_directory(path: str) -> str:
    """Removes an empty directory."""
    try:
        os.rmdir(path)
        return f"Directory '{path}' removed successfully."
    except Exception as e:
        return f"Error: {str(e)}"


def remove_directory_tree(path: str) -> str:
    """Deletes a directory and all its contents."""
    try:
        shutil.rmtree(path)
        return f"Directory tree '{path}' deleted successfully."
    except Exception as e:
        return f"Error: {str(e)}"


# ===============================
# FILE OPERATIONS
# ===============================

def create_file(filename: str, content: str = "") -> str:
    """Creates a file with optional content."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"File '{filename}' created successfully."
    except Exception as e:
        return f"Error: {str(e)}"


def remove_file(filename: str) -> str:
    """Deletes a file."""
    try:
        os.remove(filename)
        return f"File '{filename}' removed successfully."
    except Exception as e:
        return f"Error: {str(e)}"


def rename_path(old_name: str, new_name: str) -> str:
    """Renames a file or directory."""
    try:
        os.rename(old_name, new_name)
        return f"Renamed '{old_name}' to '{new_name}'."
    except Exception as e:
        return f"Error: {str(e)}"


# ===============================
# COPY & MOVE
# ===============================

def copy_file(src: str, dst: str) -> str:
    """Copies a file."""
    try:
        shutil.copy(src, dst)
        return f"Copied file from '{src}' to '{dst}'."
    except Exception as e:
        return f"Error: {str(e)}"


def copy_directory(src: str, dst: str) -> str:
    """Copies a directory recursively."""
    try:
        shutil.copytree(src, dst)
        return f"Copied directory from '{src}' to '{dst}'."
    except Exception as e:
        return f"Error: {str(e)}"


def move_path(src: str, dst: str) -> str:
    """Moves a file or directory."""
    try:
        shutil.move(src, dst)
        return f"Moved '{src}' to '{dst}'."
    except Exception as e:
        return f"Error: {str(e)}"


# ===============================
# PATH UTILITIES
# ===============================

def path_exists(path: str) -> bool:
    """Checks if a path exists."""
    return os.path.exists(path)


def is_file(path: str) -> bool:
    """Checks if the path is a file."""
    return os.path.isfile(path)


def is_directory(path: str) -> bool:
    """Checks if the path is a directory."""
    return os.path.isdir(path)


def get_absolute_path(path: str) -> str:
    """Returns the absolute path."""
    return os.path.abspath(path)


def split_path(path: str):
    """Splits a path into (head, tail)."""
    return os.path.split(path)


def join_paths(*paths: str) -> str:
    """Joins multiple paths into one."""
    return os.path.join(*paths)


# ===============================
# SYSTEM / TERMINAL
# ===============================

def run_system_command(command: str) -> str:
    """Runs a system command."""
    try:
        exit_code = os.system(command)
        return f"Command executed with exit code {exit_code}"
    except Exception as e:
        return f"Error: {str(e)}"


def clear_terminal_unix() -> str:
    """Clears terminal on Unix/Linux/macOS."""
    os.system("clear")
    return "Terminal cleared (Unix/macOS)"


def clear_terminal_windows() -> str:
    """Clears terminal on Windows."""
    os.system("cls")
    return "Terminal cleared (Windows)"

