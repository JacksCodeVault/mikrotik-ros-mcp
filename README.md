# MikroTik Documentation MCP Server

This project provides a Model Context Protocol (MCP) server that enables semantic search and retrieval of MikroTik RouterOS documentation. It is designed to be used with AI agents (like Gemini CLI, Cursor, or VS Code) to provide accurate, context-aware information about MikroTik configurations and features.

## Project Structure

- `mikrotik-docs-processor/`: Tools and raw data for processing documentation.
  - `mikrotik_markdown_docs/`: Cleaned Markdown documentation organized by Space (ROS, UM, SWOS, RKB).
- `mikrotik-mcp-server/`: The core MCP server implementation.
- `Dockerfile` & `docker-compose.yml`: Containerization for easy deployment.

## Features

- **Semantic Search**: Use vector search to find relevant documentation based on natural language queries.
- **Deep Context**: Retrieve full document contents for detailed analysis.
- **Multi-Space Support**: Access RouterOS (ROS), User Manuals (UM), SwOS, and the RouterOS Knowledge Base (RKB).
- **Docker-Ready**: Optimized for running in a containerized environment.

## Getting Started

### Prerequisites

- Docker installed on your system.
- Git (for version control).

### Running with Docker (Recommended)

1. Build the Docker image:
   ```bash
   docker build -t mikrotik-docs-mcp-server .
   ```

2. Run the container:
   ```bash
   docker run -i --rm mikrotik-docs-mcp-server
   ```

### Integration with Gemini CLI

Add the following to your `config.json`:

```json
"mikrotik-docs": {
  "command": "docker",
  "args": ["run", "-i", "--rm", "mikrotik-docs-mcp-server"]
}
```

## Available Tools

- `search_docs(query, n_results)`: Performs a vector search for a given query.
- `read_doc(path)`: Reads the full content of a specific documentation file.
- `list_spaces()`: Lists all available documentation spaces.

## Development

The documentation is processed from the MikroTik help pages into Markdown format. The processed files are stored in `mikrotik-docs-processor/mikrotik_markdown_docs/`.

## License

Refer to the original MikroTik documentation for licensing information regarding the content. This server implementation is provided as-is.
