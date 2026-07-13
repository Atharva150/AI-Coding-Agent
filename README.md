# 🤖 AI Coding Agent (Python + OpenRouter)

An AI-powered coding assistant built in Python using the OpenAI SDK and OpenRouter. The agent can inspect a project, read files, execute Python programs, and modify source code through structured tool calling.

---

## Features

- 📂 List files and directories
- 📖 Read source code files
- ✍️ Create and overwrite files
- ▶️ Execute Python programs with optional arguments
- 🔄 Multi-step agent loop
- 🛡️ Secure working directory sandbox
- 🧠 OpenAI Function Calling / Tool Calling
- 💬 CLI interface with optional verbose mode

---

## Tech Stack

- Python 3
- OpenAI Python SDK
- OpenRouter API
- python-dotenv
- argparse
- subprocess
- JSON Schema Tool Calling

---

## Project Structure

```
.
├── calculator/
│   ├── main.py
│   ├── tests.py
│   ├── lorem.txt
│   └── pkg/
│       ├── calculator.py
│       └── render.py
│
├── functions/
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   ├── run_python_file.py
│   └── call_function.py
│
├── prompts.py
├── main.py
├── test_*.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Available AI Tools

### 📂 get_files_info()

Lists files and directories inside the permitted working directory.

Example:

```
What files are in the pkg directory?
```

---

### 📖 get_file_content()

Reads a file safely.

Features:

- Prevents path traversal
- Reads only the first 10,000 characters
- Detects truncation

Example:

```
Read calculator.py
```

---

### ✍️ write_file()

Creates or overwrites files.

Features:

- Automatically creates parent directories
- Prevents writing outside the working directory

Example:

```
Create README.md
```

---

### ▶️ run_python_file()

Executes Python scripts safely.

Features:

- Executes with subprocess
- Captures stdout
- Captures stderr
- 30-second timeout
- Supports command-line arguments

Example:

```
Run tests.py
```

---

## Security

Every tool validates file paths before performing any operation.

The agent cannot:

- Access files outside the working directory
- Read arbitrary system files
- Write outside the sandbox
- Execute non-Python files

Path validation uses:

- `os.path.abspath()`
- `os.path.normpath()`
- `os.path.commonpath()`

---

## How It Works

```
User Prompt
      │
      ▼
OpenRouter LLM
      │
      ▼
Does the model request tools?
      │
 ┌────┴────┐
 │         │
Yes        No
 │         │
 ▼         ▼
Execute    Return answer
Tool
 │
 ▼
Append Tool Result
 │
 ▼
Call Model Again
```

The agent continues reasoning until:

- a final response is generated, or
- the maximum iteration limit is reached.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/ai-agent.git

cd ai-agent
```

Install dependencies:

```bash
uv sync
```

or

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

## Usage

Ask the agent a question:

```bash
uv run main.py "What files are in the project?"
```

Verbose mode:

```bash
uv run main.py "Run tests.py" --verbose
```

Examples:

```bash
uv run main.py "Read calculator.py"

uv run main.py "Run tests.py"

uv run main.py "Create README.md"

uv run main.py "Fix the bug: 3 + 7 * 2 shouldn't be 20."
```

---

## Example Workflow

```
User:
Fix the bug in the calculator

↓

LLM

↓

Calls get_files_info()

↓

Calls get_file_content()

↓

Calls write_file()

↓

Calls run_python_file()

↓

Returns final explanation
```

---

## Future Improvements

- Conversation memory
- Recursive project search
- File editing instead of overwrite
- Multiple programming language support
- Web search integration
- Code diff generation
- Unit test generation
- Docker support
- GUI/Web interface
- Streaming responses

---

## Learning Outcomes

This project helped reinforce concepts including:

- LLM Tool Calling
- Function Calling with JSON Schema
- Prompt Engineering
- Agent Loops
- Python File Handling
- Path Security
- Subprocess Management
- Environment Variables
- CLI Development
- OpenRouter Integration
- OpenAI SDK
- Multi-step AI Agent Architecture

---

## Acknowledgements

Built while learning AI Agents through the **Boot.dev** backend curriculum and extended with additional tooling and improvements for experimentation.
