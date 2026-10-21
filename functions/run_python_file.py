import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        # If the file_path is outside the working_directory, return the error string
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
		
		# Make sure that file_path exists and points to a regular file (rather than a directory). If this check fails, return an error string
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
		
		# If the file name doesn't end with .py, return an error string
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
		
        # Assuming all those checks passed, we're going to use a subprocess to run the file.
		# But first we need to build the command to run – in the form of a list of strings. Start with something like this:
        command = ["python", abs_file_path]
		# If any additional args were provided, add them to the command list. You can use the .extend() method to do this.
        if args:
            command.extend(args)

        """
		Use the subprocess.run() function to run the command.
        This will return a CompletedProcess object to assign to a variable.
        Provide the necessary arguments to:
		Set the working directory properly.
		Capture output (stdout and stderr).
		Decode the output to strings, rather than bytes; this is done by setting text=True.
		Set a timeout of 30 seconds to prevent infinite execution.
		"""
        subprocess_result = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        """
        Build an output string based on the CompletedProcess object:
        If the process exited with a non-zero returncode, include "Process exited with code X".
        If both stdout and stderr contained no output, add "No output produced".
        Otherwise, include any text in stdout prefixed with STDOUT:, and any text in stderr prefixed with STDERR:.
        """
        output = ""
        if subprocess_result.returncode != 0:
            output += f"Process exited with code {subprocess_result.returncode}\n"
        if subprocess_result.stdout:
            output += f"STDOUT: {subprocess_result.stdout}"
        if subprocess_result.stderr:
            output += f"STDERR: {subprocess_result.stderr}"
        if not output:
            output = "No output produced"
        return output
    
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}