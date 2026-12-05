import os
import sys
from pathlib import Path

BASE = Path(os.environ.get("KG_BASE", os.path.expanduser("~/autolearn-knowledge-graph")))
CACHE = Path(os.environ.get("KG_CACHE", os.path.expanduser("~/.cache/kg-wiki")))
LANCE_DIR = CACHE / "lancedb"
os.environ.setdefault("HF_HOME", str(CACHE / "hf"))   # ~/.cache/huggingface is root-owned on this box
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")      # CPU only: never touch the GPU that Inkling uses
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

# kg_lib (stdlib only) is the one parser for note frontmatter; reuse it.
sys.path.insert(0, str(BASE / "pipeline"))

MODELS = {
    # key: (sentence-transformers model, document prefix, query prefix)
    "potion": ("minishlab/potion-base-8M", "", ""),
    "nomic": ("nomic-ai/nomic-embed-text-v1.5", "search_document: ", "search_query: "),
}
# fastembed (ONNX, no torch) name for the graph store embedder; models not listed use llamabot's default.
FASTEMBED_NAMES = {"nomic": "nomic-ai/nomic-embed-text-v1.5-Q"}
DEFAULT_MODEL = os.environ.get("KG_EMBED_MODEL", "nomic")
TORCH_THREADS = int(os.environ.get("KG_TORCH_THREADS", "8"))
