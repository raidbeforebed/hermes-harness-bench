#!/usr/bin/env python3
"""Display registry for the published benchmark results.

One place, because there were two. `publish.py` and `make_charts.py` each carried
their own copy of the display names, and the copies disagreed: the table fell back to
the raw model id and still printed the row, while the chart builder filtered to its
own list and dropped anything it did not recognise. Ornith 1.5 122B published as
36/36 and never appeared in a single chart as a result.

Rules for adding a model:

1. Add it here with a label and a colour.
2. Position in ORDER is the table order; unlisted models sort last, alphabetically,
   so an unregistered model still renders under its own name in grey instead of
   vanishing. `tests/test_publish.py` fails until the entry exists, which is the
   prompt to give it a proper name rather than the raw provider id.

A label now carries the run's configuration as well as its name. `label(model)` alone
means "no configuration stated" and reads `(configuration unrecorded)`; pass the
record's config block and the same base label qualifies itself:

    LFM3 1.7B (llama.cpp)                       the registry entry
    LFM3 1.7B (llama.cpp, not thinking)        run under nothink-q8kv
    LFM3 1.7B (llama.cpp, q8kv, thinking unstated)
    LFM3 1.7B (llama.cpp, configuration unrecorded)   a row from before 2026-11-01

The wording and the token both come from tools/result_key.py, which is the one rule the
publisher, the exporter and every surface share.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import result_key  # noqa: E402

# model id -> human label. The id is exactly what hbench recorded.
LABEL = {
    "deepseek-v4.1-flash:1017": "DeepSeek V4.1 Flash",
    "glm-5.3-flash:cloud": "GLM-5.3 Flash",
    "minimax-m3.1-flash:cloud": "MiniMax M3.1 Flash",
    "ornith/ornith-1.5-122b:free": "Ornith 1.5 122B (free)",
    "poolside/laguna-s-2.1:free": "Laguna S 2.1 (free)",
    "poolside/laguna-xs-2.1:free": "Laguna XS 2.1 (free)",
    "qwen/qwen4-max:free": "Qwen 4 Max (free)",
    "meituan/longcat-2.5:free": "LongCat 2.5 (free)",
    "tencent/hy4-flash:free": "Hunyuan 4 Flash (free)",
    "beam:cloud": "Beam",
    "gemma4:cloud": "Gemma 4 (cloud)",
    "gemma-4-26B-A4B-qat-q4_0.gguf": "Gemma 4 26B A4B (local)",
    "inkling-2-small:cloud": "Inkling 2 Small (cloud)",
    "Qwen3.6-35B-A3B-UD-Q4_K_M": "Qwen3.6 35B (local)",
    # The SENTINEL-managed server records the weights path rather than a short id, so the
    # eighteen-task series from /mnt/fast lands under the same label as its twelve-task rows.
    "/home/chris/models/Qwen3.6-35B-A3B-MTP/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf": "Qwen3.6 35B (local)",
    "Qwen4-35B-A3B-UD-IQ2_XXS": "Qwen 4 35B A3B (local, IQ2_XXS)",
    "nemotron-3.5-lightning-30b-a3b": "Nemotron 3.5 Lightning 30B (local)",
    "Groot-19B-A3B-261023": "Groot 19B (local)",
    "LFM2.5-24B-A2B": "LFM2.5 24B (local)",
    "lfm3-64k": "LFM3 1.7B (local, reason on)",
    "/home/chris/Agent_Fast/qwen36-drafters/LFM3-1.7B-Q4_K_M.gguf": "LFM3 1.7B (llama.cpp)",
    "LFM3-1.7B-Q4_K_M.gguf": "LFM3 1.7B (llama.cpp)",
    "/home/chris/Agent_Fast/qwen36-drafters/Ornith-1.5-9B-Q4_K_M.gguf":    "Ornith 1.5 9B (llama.cpp)",
    "Ornith-1.5-9B-Q4_K_M.gguf": "Ornith 1.5 9B (llama.cpp)",
    "/home/chris/Agent_Fast/qwen36-drafters/Ternary-Bonsai-2-9B-Q2_0.gguf": "Bonsai 2 9B (ternary Q2_0)",
    "/home/chris/Agent_Fast/qwen36-drafters/GLM-4.7-Flash-Q4_K.gguf": "GLM-4.7-Flash 30B (local)",
    "/home/chris/Agent_Fast/qwen36-drafters/Logics-MLLM_Logics-SWE-Qwen3.6-35B-A3B-Q3_K_S.gguf": "Logics-SWE Qwen3.6 35B (local)",
    "ornith9b-64k": "Ornith 1.5 9B (local)",
    "poolside/laguna-s-2.1": "Laguna S 2.1",
    "poolside/laguna-xs-2.1": "Laguna XS 2.1",
}

# Distinct hues, dark-background legible. The local model is red on purpose: it is
# the row a reader compares against everything else on the cost chart.
COLOUR = {
    "deepseek-v4.1-flash:1017": "#4fd1a5",
    "glm-5.3-flash:cloud": "#7aa2f7",
    "minimax-m3.1-flash:cloud": "#bb9af7",
    "ornith/ornith-1.5-122b:free": "#7dcfff",
    "poolside/laguna-s-2.1:free": "#2ac3de",
    "poolside/laguna-xs-2.1:free": "#c0caf5",
    "qwen/qwen4-max:free": "#9d7cd8",
    "meituan/longcat-2.5:free": "#ffa066",
    "tencent/hy4-flash:free": "#5fb3a1",
    "beam:cloud": "#e0af68",
    "gemma4:cloud": "#9ece6a",
    "gemma-4-26B-A4B-qat-q4_0.gguf": "#b4f9f8",
    "inkling-2-small:cloud": "#ff5f87",
    "Qwen3.6-35B-A3B-UD-Q4_K_M": "#f7768e",
    "/home/chris/models/Qwen3.6-35B-A3B-MTP/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf": "#f7768e",
    "Qwen4-35B-A3B-UD-IQ2_XXS": "#ffd166",
    "nemotron-3.5-lightning-30b-a3b": "#ff9e64",
    "Groot-19B-A3B-261023": "#bb9af7",
    "LFM2.5-24B-A2B": "#73daca",
    "lfm3-64k": "#4fd1a5",
    "/home/chris/Agent_Fast/qwen36-drafters/LFM3-1.7B-Q4_K_M.gguf": "#9ece6a",
    "LFM3-1.7B-Q4_K_M.gguf": "#9ece6a",
    "/home/chris/Agent_Fast/qwen36-drafters/Ornith-1.5-9B-Q4_K_M.gguf": "#c0caf5",
    "Ornith-1.5-9B-Q4_K_M.gguf": "#c0caf5",
    "/home/chris/Agent_Fast/qwen36-drafters/Ternary-Bonsai-2-9B-Q2_0.gguf": "#e0af68",
    "/home/chris/Agent_Fast/qwen36-drafters/GLM-4.7-Flash-Q4_K.gguf": "#f7768e",
    "/home/chris/Agent_Fast/qwen36-drafters/Logics-MLLM_Logics-SWE-Qwen3.6-35B-A3B-Q3_K_S.gguf": "#73daca",
    "ornith9b-64k": "#7dcfff",
    "poolside/laguna-s-2.1": "#2ac3de",
    "poolside/laguna-xs-2.1": "#c0caf5",
}
FALLBACK_COLOUR = "#888888"

# Where a row runs. The results table is one list of twenty-seven rows, which buries a local
# model among cloud routes and makes "what can this card do" a scan rather than a read. The
# publisher splits both tables on this field, so it is declared here beside the label rather
# than inferred from a name at render time. A model with no entry falls back to the shape of
# its id, and tests/test_publish.py fails until the entry exists.
KIND = {
    # cloud routes: API endpoints, not this machine
    "deepseek-v4.1-flash:1017": "cloud",
    "glm-5.3-flash:cloud": "cloud",
    "minimax-m3.1-flash:cloud": "cloud",
    "ornith/ornith-1.5-122b:free": "cloud",
    "poolside/laguna-s-2.1:free": "cloud",
    "poolside/laguna-xs-2.1:free": "cloud",
    "poolside/laguna-s-2.1": "cloud",
    "poolside/laguna-xs-2.1": "cloud",
    "qwen/qwen4-max:free": "cloud",
    "meituan/longcat-2.5:free": "cloud",
    "tencent/hy4-flash:free": "cloud",
    "beam:cloud": "cloud",
    "gemma4:cloud": "cloud",
    "inkling-2-small:cloud": "cloud",
    # local weights served from this machine
    "gemma-4-26B-A4B-qat-q4_0.gguf": "local",
    "Qwen3.6-35B-A3B-UD-Q4_K_M": "local",
    "/home/chris/models/Qwen3.6-35B-A3B-MTP/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf": "local",
    "Qwen4-35B-A3B-UD-IQ2_XXS": "local",
    "nemotron-3.5-lightning-30b-a3b": "local",
    "Groot-19B-A3B-261023": "local",
    "LFM2.5-24B-A2B": "local",
    "lfm3-64k": "local",
    "/home/chris/Agent_Fast/qwen36-drafters/LFM3-1.7B-Q4_K_M.gguf": "local",
    "LFM3-1.7B-Q4_K_M.gguf": "local",
    "/home/chris/Agent_Fast/qwen36-drafters/Ornith-1.5-9B-Q4_K_M.gguf": "local",
    "Ornith-1.5-9B-Q4_K_M.gguf": "local",
    "/home/chris/Agent_Fast/qwen36-drafters/Ternary-Bonsai-2-9B-Q2_0.gguf": "local",
    "/home/chris/Agent_Fast/qwen36-drafters/GLM-4.7-Flash-Q4_K.gguf": "local",
    "/home/chris/Agent_Fast/qwen36-drafters/Logics-MLLM_Logics-SWE-Qwen3.6-35B-A3B-Q3_K_S.gguf": "local",
    "ornith9b-64k": "local",
}

KIND_TITLES = {
    "cloud": "Cloud models (API routes)",
    "local": "Local models (served on this machine)",
}
KIND_NOTE = {
    "cloud": "Hosted endpoints. Throughput and wall time include the network and the provider's queue.",
    "local": "GGUF weights on the 8 GB card. Throughput is tokens over wall time, prompt reprocessing included.",
}


def kind(model: str) -> str:
    """'local' or 'cloud' for a model id, from the registry, with an id-shape fallback."""
    if model in KIND:
        return KIND[model]
    if model.startswith("/") or model.endswith(".gguf"):
        return "local"
    return "cloud"

# Table and legend order: perfect-scoring models first, then the rest.
ORDER = [
    "deepseek-v4.1-flash:1017",
    "glm-5.3-flash:cloud",
    "minimax-m3.1-flash:cloud",
    "ornith/ornith-1.5-122b:free",
    "poolside/laguna-s-2.1:free",
    "poolside/laguna-xs-2.1:free",
    "qwen/qwen4-max:free",
    "meituan/longcat-2.5:free",
    "tencent/hy4-flash:free",
    "beam:cloud",
    "gemma4:cloud",
    "inkling-2-small:cloud",
    "Qwen3.6-35B-A3B-UD-Q4_K_M",
    "/home/chris/models/Qwen3.6-35B-A3B-MTP/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf",
    "Qwen4-35B-A3B-UD-IQ2_XXS",
    "nemotron-3.5-lightning-30b-a3b",
    "lfm3-64k",
    "/home/chris/Agent_Fast/qwen36-drafters/LFM3-1.7B-Q4_K_M.gguf",
    "LFM3-1.7B-Q4_K_M.gguf",
    "/home/chris/Agent_Fast/qwen36-drafters/Ornith-1.5-9B-Q4_K_M.gguf",
    "Ornith-1.5-9B-Q4_K_M.gguf",
    "/home/chris/Agent_Fast/qwen36-drafters/Ternary-Bonsai-2-9B-Q2_0.gguf",
    "/home/chris/Agent_Fast/qwen36-drafters/GLM-4.7-Flash-Q4_K.gguf",
    "/home/chris/Agent_Fast/qwen36-drafters/Logics-MLLM_Logics-SWE-Qwen3.6-35B-A3B-Q3_K_S.gguf",
]

# Pareto label placement: (dx, dy, text-anchor) per model id. Hand-tuned because the
# perfect-scoring models sit within a few thousand tokens of each other on the x axis
# and three of them share y = 100%. Keyed by model, so two configurations of one model
# share a placement; the collision pass in make_charts.py separates them afterwards.
PARETO_OFFSET = {
    "deepseek-v4.1-flash:1017": (0, -20, "end"),
    "glm-5.3-flash:cloud": (-14, 26, "end"),
    "minimax-m3.1-flash:cloud": (14, 26, "end"),
    "ornith/ornith-1.5-122b:free": (0, -20, "middle"),
    "beam:cloud": (0, -20, "middle"),
    "Qwen3.6-35B-A3B-UD-Q4_K_M": (0, 28, "middle"),
    "nemotron-3.5-lightning-30b-a3b": (0, 28, "middle"),
}


def base_label(model: str) -> str:
    """Human name for a model id alone, falling back to the id itself."""
    return LABEL.get(model, model)


def label(model: str, config: dict | None = None) -> str:
    """Human name for one row: the model and, inside the same parenthesis, its configuration.

    A model that published under two configurations gets two labels and therefore two rows,
    which is the whole point: the reader must be able to see that the better number came
    from the other setting. ``config=None`` is "nothing recorded", never a guess.
    """
    base = base_label(model)
    qualifier = result_key.descriptor(config)
    if base.endswith(")"):
        return f"{base[:-1]}, {qualifier})"
    return f"{base} ({qualifier})"


def short(model: str) -> str:
    """Just the model, with any "(cloud)/(local)/(free)/(llama.cpp)" tag removed.

    For a scatter plot, where a label has to fit beside a dot and the full qualified label
    cannot. Where two rows of one model share a short name the caller disambiguates them
    itself, because only the caller knows which rows are on its chart.
    """
    base = base_label(model)
    return base.split(" (")[0].strip() if " (" in base else base


def colour(model: str) -> str:
    return COLOUR.get(model, FALLBACK_COLOUR)


def sort_key(model: str, config: dict | None = None) -> tuple:
    """Registry order first, then anything unregistered alphabetically.

    The model is the primary key and the configuration the secondary one, so a model's
    configurations are adjacent and appear in the same fixed order for every model
    (not-thinking, then thinking, then unstated, then unrecorded).
    """
    return (ORDER.index(model) if model in ORDER else len(ORDER),
            base_label(model),
            result_key.config_rank(config),
            result_key.token(config) or "")


def unregistered(models) -> list[str]:
    """Model ids present in the data with no display name yet."""
    return sorted(m for m in models if m not in LABEL)
