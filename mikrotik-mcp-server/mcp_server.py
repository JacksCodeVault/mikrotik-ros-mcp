import os
from mcp.server.fastmcp import FastMCP
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Initialize FastMCP
mcp = FastMCP("MikroTik Documentation")

# Configuration
DEFAULT_DOCS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mikrotik-docs-processor", "mikrotik_markdown_docs")
DOCS_DIR = os.getenv("MIKROTIK_DOCS_DIR", DEFAULT_DOCS_DIR)

class Searcher:
    def __init__(self):
        self.documents = []
        self.paths = []
        self.titles = []
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = None

    def index(self):
        if not os.path.exists(DOCS_DIR):
            return f"Error: Documentation directory not found at {DOCS_DIR}"
        
        self.documents = []
        self.paths = []
        self.titles = []
        
        count = 0
        for root, _, files in os.walk(DOCS_DIR):
            for file in files:
                if file.endswith(".md"):
                    path = os.path.join(root, file)
                    rel_path = os.path.relpath(path, DOCS_DIR).replace("\\", "/")
                    
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        
                    if not content.strip():
                        continue
                        
                    self.documents.append(content)
                    self.paths.append(rel_path)
                    self.titles.append(file[:-3])
                    count += 1
        
        if self.documents:
            self.tfidf_matrix = self.vectorizer.fit_transform(self.documents)
            return f"Successfully indexed {count} files."
        else:
            return "No documents found to index."

    def search(self, query, n_results=5):
        if self.tfidf_matrix is None:
            res = self.index()
            if "Error" in res:
                return res
        
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        indices = np.argsort(similarities)[::-1][:n_results]
        
        output = []
        for idx in indices:
            if similarities[idx] == 0:
                continue
            path = self.paths[idx]
            title = self.titles[idx]
            score = similarities[idx]
            content = self.documents[idx]
            snippet = content[:500] + "..." if len(content) > 500 else content
            output.append(f"### {title} (Path: {path}, Score: {score:.4f})\n\n{snippet}\n")
            
        return "\n---\n".join(output) if output else "No results found for your query."

searcher = Searcher()

@mcp.tool()
def search_docs(query: str, n_results: int = 5):
    """Search the MikroTik documentation using TF-IDF vector search.
    
    Args:
        query: The search query.
        n_results: Number of results to return (default 5).
    """
    return searcher.search(query, n_results)

@mcp.tool()
def read_doc(path: str):
    """Read a specific documentation file by its relative path.
    
    Args:
        path: The relative path to the file (e.g., 'ROS/Bridging-and-Switching_328068.md').
    """
    full_path = os.path.join(DOCS_DIR, path)
    if not os.path.exists(full_path):
        return f"Error: File not found at {path}"
        
    with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

@mcp.tool()
def list_spaces():
    """List all available documentation spaces."""
    if not os.path.exists(DOCS_DIR):
        return []
    return [d for d in os.listdir(DOCS_DIR) if os.path.isdir(os.path.join(DOCS_DIR, d))]

if __name__ == "__main__":
    # Pre-index on startup
    print("Initializing search index...")
    print(searcher.index())
    mcp.run()
