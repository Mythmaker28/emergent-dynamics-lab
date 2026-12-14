"""Bind the PR35 source capsule, even in a checkout with another edlab."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

PAPER = Path(__file__).resolve().parents[2] / "paper/causal-persistence-ownership-01"
CAPSULE = PAPER / "source_model"
MANIFEST_SHA256 = "6b68184185d6225a1cfbae7d175fcf06609e17d0d81ebd38b4af8475513a2884"
SOURCE = "06fd9524f5c7ffb329ee850a10bd9959f2f0bde5"


def _bind():
    raw = (PAPER / "INPUT_MANIFEST.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != MANIFEST_SHA256:
        raise ValueError("unexpected PR35 input manifest")
    manifest = json.loads(raw)
    entry = "experiments/individuation/causal_confirm.py"
    for item in manifest["files"]:
        path = item["source_path"]
        if path.startswith("edlab/") or path == entry:
            if (item["source_commit"] != SOURCE or
                    hashlib.sha256((CAPSULE / path).read_bytes()).hexdigest() != item["sha256"]):
                raise ValueError(f"PR35 source mismatch: {path}")

    # The archived script imports edlab by absolute name. Limit the alias to
    # module initialization, leaving a different installed edlab untouched.
    def modules():
        return {k: v for k, v in sys.modules.copy().items()
                if k == "edlab" or k.startswith("edlab.")}

    saved = modules()
    for name in saved:
        del sys.modules[name]
    sys.path.insert(0, str(CAPSULE))
    try:
        spec = importlib.util.spec_from_file_location("_mr00_cc", CAPSULE / entry)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for obj in modules().values():
            if not Path(obj.__file__).resolve().is_relative_to(CAPSULE):
                raise ImportError("mixed edlab sources")
        return module
    finally:
        sys.path.pop(0)
        for name in modules():
            del sys.modules[name]
        sys.modules.update(saved)


cc = _bind()
