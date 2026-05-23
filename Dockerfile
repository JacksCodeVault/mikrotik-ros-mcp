# Use a slim Python image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV MIKROTIK_DOCS_DIR=/app/docs

# Set working directory
WORKDIR /app

# Install system dependencies (needed for scikit-learn/numpy if no wheels)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install --no-cache-dir \
    mcp \
    scikit-learn \
    numpy \
    beautifulsoup4 \
    markdownify \
    requests

# Copy the documentation and server code
COPY mikrotik-docs-processor/mikrotik_markdown_docs /app/docs
COPY mikrotik-mcp-server/mcp_server.py /app/mcp_server.py

# Expose port (FastMCP defaults to stdio, but good for reference if switching to SSE)
# EXPOSE 8000

# Run the server
ENTRYPOINT ["python", "mcp_server.py"]
