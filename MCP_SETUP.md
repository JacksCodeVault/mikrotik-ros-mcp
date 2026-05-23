# MCP Server Integration Guide

This guide explains how to connect the **MikroTik Documentation MCP** to your preferred AI development tools.

## Prerequisites
Ensure you have the required Python dependencies installed in your environment:
```bash
pip install mcp scikit-learn numpy beautifulsoup4 markdownify requests
```

---

## 1. Gemini CLI
To use this server with the Gemini CLI, add it to your `herd` configuration (usually in `.gemini/config.json` or as a project-local config).

```json
{
  "mcpServers": {
    "mikrotik-docs": {
      "command": "python",
      "args": ["C:/Users/Dev-Jack/Desktop/MCPs/mikrotik-mcp-server/mcp_server.py"],
      "env": {
        "PYTHONPATH": "C:/Users/Dev-Jack/Desktop/MCPs/mikrotik-mcp-server"
      }
    }
  }
}
```

---

## 2. Claude Code (Anthropic CLI)
Add the server to your Claude Code configuration file (typically `~/.claude.json` or through the interactive config).

```json
{
  "mcpServers": {
    "mikrotik": {
      "command": "python",
      "args": ["C:/Users/Dev-Jack/Desktop/MCPs/mikrotik-mcp-server/mcp_server.py"]
    }
  }
}
```

---

## 3. VS Code / Cursor (via MCP Extension)
If you are using an MCP-compatible extension (like the official Anthropic MCP extension or similar):

1.  Open the MCP settings in your IDE.
2.  Add a new server:
    *   **Name:** MikroTik Docs
    *   **Type:** `command`
    *   **Command:** `python`
    *   **Args:** `C:/Users/Dev-Jack/Desktop/MCPs/mikrotik-mcp-server/mcp_server.py`

---

## 4. Cline / Roo Code (VS Code Extensions)
These extensions often use a central `config.json`. Add the entry below:

```json
"mikrotik-docs": {
  "command": "python",
  "args": ["C:/Users/Dev-Jack/Desktop/MCPs/mikrotik-mcp-server/mcp_server.py"],
  "disabled": false,
  "autoApprove": []
}
```

---

## 5. Manual Execution (Standard MCP over Stdio)
You can run the server manually to test it. It communicates over `stdin`/`stdout`.

```bash
cd mikrotik-mcp-server
python mcp_server.py
```
*Note: The server will wait for JSON-RPC input. It is designed to be managed by a host application.*

---

## 6. Docker (Recommended for Isolation)
You can run the MCP server as a containerized service. This ensures all dependencies are isolated.

### Build the Image
```bash
docker build -t mikrotik-docs-mcp-server .
```

### Run Locally (for testing)
```bash
docker run -it mikrotik-docs-mcp-server
```

### Integration Configuration
When using Docker with MCP hosts (like Claude or Gemini CLI), you need to change the `command` to `docker run`.

**Example for Claude/Gemini CLI:**
```json
{
  "mcpServers": {
    "mikrotik-docker": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "mikrotik-docs-mcp-server"]
    }
  }
}
```
*Note: The `-i` (interactive) flag is required because MCP communicates over stdio.*

### 7. Docker Compose (Simplified Orchestration)
You can use the provided `docker-compose.yml` to manage the build and run lifecycle more easily.

**Build and Run (Test):**
```bash
docker compose up --build
```

**Integration Configuration:**
If you prefer to use `docker compose` in your tool configurations:
```json
{
  "mcpServers": {
    "mikrotik-compose": {
      "command": "docker",
      "args": ["compose", "run", "--rm", "mikrotik-docs-mcp-server"]
    }
  }
}
```

---

## Troubleshooting
- **Pathing:** Always use absolute paths for the `mcp_server.py` script and the `mikrotik_markdown_docs` directory to ensure the server can find the data regardless of where the host tool is launched.
- **Python Environment:** If using a virtual environment (venv), replace `python` in the commands above with the absolute path to your venv's python executable (e.g., `C:/path/to/venv/Scripts/python.exe`).
