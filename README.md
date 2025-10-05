# Task Manager MCP Server

A FastAPI-based Task Manager application with Model Context Protocol (MCP) server integration for Gemini CLI.

## Project Structure

```
task-manager-mcp/
├── app.py              # FastAPI application
├── server.py           # MCP Server
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Features

- ✅ FastAPI REST API for task management
- ✅ MCP Server with 6 tools
- ✅ Integration with Gemini CLI
- ✅ CRUD operations for tasks

## Installation

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd task-manager-mcp
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Step 1: Start the FastAPI Server

Open a terminal and run:

```bash
python app.py
```

The API will be available at `http://localhost:8000`

You can test it by visiting: `http://localhost:8000/docs`

### Step 2: Configure Gemini CLI for MCP

Create or edit the Gemini CLI configuration file:

**On Windows:** `%APPDATA%\gemini-cli\mcp_config.json`  
**On macOS/Linux:** `~/.config/gemini-cli/mcp_config.json`

Add the following configuration:

```json
{
  "mcpServers": {
    "task-manager": {
      "command": "python",
      "args": ["C:/path/to/your/project/server.py"],
      "env": {}
    }
  }
}
```

**Important:** Replace `C:/path/to/your/project/server.py` with the actual absolute path to your `server.py` file.

### Step 3: Verify MCP Server in Gemini CLI

List available MCP servers:

```bash
gemini mcp list
```

You should see `task-manager` in the list.

## Available MCP Tools

The MCP server provides 6 tools:

1. **create_task** - Create a new task
2. **get_all_tasks** - Get all tasks
3. **get_task** - Get a specific task by ID
4. **update_task** - Update an existing task
5. **delete_task** - Delete a task
6. **get_api_status** - Check API status

## Usage Examples

### Using Gemini CLI

Start an interactive session:

```bash
gemini chat
```

Then use the MCP tools:

```
> Create a task called "Buy groceries" with description "milk, eggs, bread"

> Show me all my tasks

> Update task 1 to mark it as completed

> Delete task 1
```

### Direct API Testing

You can also test the FastAPI endpoints directly:

```bash
# Create a task
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"milk, eggs, bread","completed":false}'

# Get all tasks
curl "http://localhost:8000/tasks"

# Get specific task
curl "http://localhost:8000/tasks/1"

# Update task
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"milk, eggs, bread","completed":true}'

# Delete task
curl -X DELETE "http://localhost:8000/tasks/1"
```

## Screen Recording Requirements

Your screen recording should show:

1. ✅ Starting the FastAPI server (`python app.py`)
2. ✅ Testing the API (visit `http://localhost:8000/docs`)
3. ✅ Configuring MCP in Gemini CLI
4. ✅ Running `gemini mcp list` command
5. ✅ Using MCP tools through Gemini CLI:
   - Create a task
   - List all tasks
   - Update a task
   - Delete a task

## Troubleshooting

### MCP Server Not Showing in Gemini CLI

1. Check the config file path is correct
2. Verify the absolute path to `server.py` in the config
3. Make sure FastAPI server is running
4. Restart Gemini CLI

### API Connection Errors

1. Ensure FastAPI is running on port 8000
2. Check if another service is using port 8000
3. Verify `BASE_URL` in `server.py` is correct

### Python Module Errors

Make sure you've installed all requirements:
```bash
pip install -r requirements.txt
```

## Technologies Used

- **FastAPI** - Modern web framework for building APIs
- **FastMCP** - MCP server implementation
- **Uvicorn** - ASGI server
- **HTTPX** - HTTP client for Python
- **Pydantic** - Data validation

## Author

[Your Name]

## License

MIT License