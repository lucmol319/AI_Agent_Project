# Python AI Agent

This project is a lightweight coding agent built in Python. It uses an LLM through the official OpenAI Python SDK and routes the model's responses through a small set of built-in tools so it can inspect files, edit code, and execute Python in a controlled workspace.

This is to create an agent that behaves more like a helpful coding collaborator than a chat-only assistant: it can browse a project, reason about what is needed, make changes, run code, and iterate when results are incomplete or incorrect.

## What this project is about

This repository is a practical playground for experimenting with:

- Tool-using AI agents
- Function calling with an LLM
- File inspection and code modification loops
- Safe, scoped execution inside a working directory
- Using free model access from OpenRouter through the OpenAI SDK

It is designed to help explore how AI systems can move from "answering" to "doing" by combining language reasoning with real actions on a filesystem and Python runtime.

## Tools and stack

- Python 3.13+
- OpenAI Python SDK
- OpenRouter API for model access
- python-dotenv for environment configuration
- Custom tool wrappers for:
  - listing files and folders
  - reading file contents
  - running Python files
  - writing or overwriting files

## How it works

The main flow is simple:

1. The user sends a prompt to the app.
2. The app loads the OpenRouter API key from an environment file.
3. It creates an OpenAI client pointed at the OpenRouter endpoint.
4. It sends the user request and a system prompt describing the available tools.
5. The model decides whether it needs to use a tool before answering.
6. If a tool call is needed, the app invokes a Python function such as reading code, running a script, or writing a file.
7. The result is sent back to the model, which can continue reasoning or produce a final answer.

This creates an iterative loop where the model can examine real project state, modify code, and validate its work by running Python.

The working directory is intentionally limited to the `./calculator` folder in `config.py`, which keeps the agent focused and helps prevent it from wandering across unrelated files.

## Project structure

- `main.py` - entry point for the agent
- `config.py` - project configuration and working directory
- `prompts.py` - system prompt telling the model how to use tools
- `functions/` - tool implementations
  - `get_files_info.py`
  - `get_file_content.py`
  - `run_python_file.py`
  - `write_file.py`
  - `call_function.py`
- `calculator/` - the project area the agent can operate on

## How to use it

The recommended way to run this project is from a **WSL/Linux terminal** with
[`uv`](https://docs.astral.sh/uv/) installed. Run the commands below from the
repository root in that terminal. If you open the repository in both Windows
and WSL, treat them as separate environments: each operating system needs its
own `.venv`. Do not activate a Windows-created environment from WSL, or vice
versa.

1. Create a `.env` file in the repository root and add your OpenRouter API key:

```bash
OPENROUTER_API_KEY=your_api_key_here
```

2. Create or synchronize the project environment and install its dependencies:

```bash
uv sync
```

3. Run the agent with a prompt:

```bash
uv run python main.py "Inspect the calculator project and explain how it works"
```

For verbose output:

```bash
uv run python main.py "Fix the calculator bug and validate the result" --verbose
```

`uv run` uses the project's `.venv` automatically, so you do not need to
activate it with `source .venv/bin/activate`. If you prefer activation in WSL,
first run `uv sync`, then activate with that command and run the agent using
`python main.py ...`.

You can also run `uv sync` and `uv run` from PowerShell, but that creates and
uses a Windows virtual environment, separate from the one used in WSL. Choose
one environment for a given shell and consistently run the project there.

The model will decide which built-in tools it needs to read files, run code, or write changes.

## Example workflow

A typical use case is:

- ask the agent to inspect a project
- have it read files and understand the current implementation
- ask it to make a change
- let it run Python to test the result
- review the output and iterate if needed

This turns the agent into a mini software engineering loop that combines reasoning, execution, and verification.

## How it develops AI skills

This project is useful for learning and practicing AI agent behavior because it demonstrates several important skills:

- Planning: the model decides what actions are needed before answering
- Tool use: it can call functions to fetch data and perform work instead of only generating text
- Grounded reasoning: the agent uses real files and runtime outputs rather than relying only on prompt memory
- Iteration: it can try a fix, run code, and revise based on results
- Structured problem solving: the agent learns to break tasks into steps and verify them
- Software collaboration: the model works in a codebase as if it were a coding assistant

In other words, this is not only a demo app; it is a training ground for building more capable AI systems that can reason, act, and improve through tool use.

## Ideas for extensions

Could extend this project with:

- More safe tool restrictions and validation
- A richer project browser
- Support for testing frameworks
- A local or remote memory system
- Multi-agent collaboration
- More advanced prompts for debugging and refactoring
- Fix harder and more complex bugs
- Refactor sections of code
- Add entirely new features
- Other LLM providers
- Other OpenRouter models (pinning a specific :free model instead of openrouter/free)
- Giving it more functions to call
- Other codebases (commit your changes before running the agent on a codebase, so you can always revert)
- Have API key exposed in the shell environment.
- Configure OPENROUTER_API_KEY.

## Summary

This project shows how to build a practical Python-based AI coding agent that uses a real model, tool calling, file access, and script execution to perform software tasks. It is a strong starting point for experimenting with AI agents that can do useful work instead of only generating text.
