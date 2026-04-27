#!/usr/bin/env python3
"""
Daily Reflection Tree Agent
DeepThought Fellowship Assignment - Part B

Loads the tree from reflection-tree.json and walks an employee through
a deterministic, LLM-free end-of-day reflection session.

Usage:
    python3 agent.py
    python3 agent.py --tree path/to/reflection-tree.json
    python3 agent.py --silent   (for testing: shows state at end)
"""

import json
import sys
import os
import time
import argparse
from pathlib import Path

# ─────────────────────────────────────────────
# ANSI colour helpers
# ─────────────────────────────────────────────

RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
CYAN    = "\033[36m"
YELLOW  = "\033[33m"
GREEN   = "\033[32m"
MAGENTA = "\033[35m"
BLUE    = "\033[34m"
WHITE   = "\033[97m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text, delay=0.018, colour=""):
    """Print text character by character for a contemplative feel."""
    for char in text:
        sys.stdout.write(colour + char + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def divider(char="─", width=60, colour=DIM):
    print(colour + char * width + RESET)

# ─────────────────────────────────────────────
# State management
# ─────────────────────────────────────────────

class ReflectionState:
    def __init__(self):
        self.answers = {}           # node_id → {label, value}
        self.signals = {
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"altrocentric": 0, "selfcentric": 0},
        }
        self.dominant = {}          # axis1/axis2/axis3 → dominant pole

    def apply_signal(self, signal: str):
        """Parse and apply a signal string like 'axis1:internal'."""
        if not signal or ":" not in signal:
            return
        parts = signal.split(":")
        if len(parts) == 2:
            axis, pole = parts
            if axis in self.signals and pole in self.signals[axis]:
                self.signals[axis][pole] += 1
        elif len(parts) == 3 and parts[2]:
            # dominant signal like 'axis1:dominant:internal'
            axis_key = parts[0]
            self.dominant[axis_key] = parts[2]

    def get_dominant(self, axis: str) -> str:
        """Return the dominant pole for an axis, or 'balanced'."""
        if axis in self.dominant:
            return self.dominant[axis]
        counts = self.signals.get(axis, {})
        if not counts:
            return "balanced"
        max_val = max(counts.values())
        winners = [k for k, v in counts.items() if v == max_val]
        return winners[0] if len(winners) == 1 else "balanced"

    def interpolate(self, text: str) -> str:
        """Replace {NODE_ID.field} placeholders with stored answer values."""
        import re
        def replace_ref(match):
            node_id = match.group(1)
            field = match.group(2)
            answer = self.answers.get(node_id, {})
            return str(answer.get(field, match.group(0)))

        # Replace {NODE_ID.label} and {NODE_ID.value}
        text = re.sub(r"\{([A-Z0-9_]+)\.(label|value)\}", replace_ref, text)

        # Replace {axis1.dominant}, {axis2.dominant}, etc.
        for axis in ["axis1", "axis2", "axis3"]:
            dom = self.get_dominant(axis)
            text = text.replace(f"{{{axis}.dominant}}", dom)
            # Human-readable label
            labels = {
                "internal": "internal locus", "external": "external locus",
                "contribution": "contribution", "entitlement": "entitlement",
                "altrocentric": "altrocentric", "selfcentric": "self-centric",
                "balanced": "balanced"
            }
            text = text.replace(f"{{{axis}.dominant_label}}", labels.get(dom, dom))

        return text

# ─────────────────────────────────────────────
# Tree loading
# ─────────────────────────────────────────────

def load_tree(path: str) -> dict:
    """Load and index the tree by node id."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {node["id"]: node for node in data["nodes"]}

# ─────────────────────────────────────────────
# Condition evaluator
# ─────────────────────────────────────────────

def evaluate_condition(condition: str, state: ReflectionState, answers: dict) -> bool:
    """
    Evaluate routing conditions. Supports:
    - 'NODE_ID.value IN [val1, val2]'
    - 'state.axisN.pole > state.axisN.pole'
    - 'state.axisN.pole >= state.axisN.pole'
    - 'state.axisN.dominant = value'
    """
    condition = condition.strip()

    # NODE_ID.value IN [val1, val2]
    if ".value IN [" in condition:
        parts = condition.split(".value IN [")
        node_id = parts[0].strip()
        vals_str = parts[1].rstrip("]").strip()
        vals = [v.strip() for v in vals_str.split(",")]
        actual = answers.get(node_id, {}).get("value", "")
        return actual in vals

    # state.axisN.pole OP state.axisN.pole
    if "state." in condition:
        import re
        # Comparison between two signal tallies
        m = re.match(
            r"state\.(\w+)\.(\w+)\s*(>=|>|<=|<|=)\s*state\.(\w+)\.(\w+)",
            condition
        )
        if m:
            a1, p1, op, a2, p2 = m.groups()
            v1 = state.signals.get(a1, {}).get(p1, 0)
            v2 = state.signals.get(a2, {}).get(p2, 0)
            return {">=": v1 >= v2, ">": v1 > v2, "<=": v1 <= v2,
                    "<": v1 < v2, "=": v1 == v2}[op]
        # state.axisN.dominant = value
        m2 = re.match(r"state\.(\w+)\.dominant\s*=\s*(\w+)", condition)
        if m2:
            axis, expected = m2.groups()
            return state.get_dominant(axis) == expected

    return False

# ─────────────────────────────────────────────
# Node renderers
# ─────────────────────────────────────────────

def render_start(node: dict, state: ReflectionState):
    clear()
    divider("═")
    print(f"{CYAN}{BOLD}  🌙  Daily Reflection{RESET}")
    divider("═")
    print()
    slow_print("  " + state.interpolate(node["text"]), colour=WHITE)
    print()
    input(f"  {DIM}Press Enter to begin...{RESET}")

def render_question(node: dict, state: ReflectionState) -> dict:
    """Render question, collect response. Returns selected option dict."""
    clear()
    divider()
    print()
    slow_print("  " + state.interpolate(node["text"]), colour=YELLOW + BOLD)
    print()
    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {CYAN}{BOLD}[{i}]{RESET}  {opt['label']}")
    print()

    while True:
        try:
            raw = input(f"  {DIM}Your choice (1-{len(options)}): {RESET}").strip()
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                chosen = options[idx]
                # Apply per-option signal if present
                if chosen.get("signal"):
                    state.apply_signal(chosen["signal"])
                state.answers[node["id"]] = {
                    "label": chosen["label"],
                    "value": chosen["value"]
                }
                return chosen
        except (ValueError, KeyboardInterrupt):
            pass
        print(f"  {MAGENTA}Please enter a number between 1 and {len(options)}.{RESET}")

def render_decision(node: dict, state: ReflectionState) -> str:
    """Evaluate conditions and return the target node id."""
    for option in node["options"]:
        if evaluate_condition(option["condition"], state, state.answers):
            return option["target"]
    # Fallback: last option
    return node["options"][-1]["target"]

def render_reflection(node: dict, state: ReflectionState):
    clear()
    divider("·")
    print()
    text = state.interpolate(node["text"])
    slow_print("  " + text, delay=0.022, colour=GREEN)
    print()
    if node.get("signal"):
        state.apply_signal(node["signal"])
    input(f"  {DIM}Press Enter to continue...{RESET}")

def render_bridge(node: dict, state: ReflectionState):
    clear()
    print()
    print(f"  {BLUE}{DIM}" + "─" * 40 + RESET)
    slow_print("  " + state.interpolate(node["text"]), delay=0.025, colour=BLUE)
    print(f"  {BLUE}{DIM}" + "─" * 40 + RESET)
    print()
    time.sleep(1.2)

def render_summary(node: dict, state: ReflectionState):
    """Build and display the personalised end-of-session summary."""
    clear()
    divider("═")
    print(f"{CYAN}{BOLD}  📋  Your Reflection — {time.strftime('%A, %d %B %Y')}{RESET}")
    divider("═")
    print()

    # Build summary text with template interpolation
    templates = node.get("summary_templates", {})
    summary_lines = []
    axis_names = {
        "axis1": ("Agency", "internal", "external"),
        "axis2": ("Contribution", "contribution", "entitlement"),
        "axis3": ("Radius", "altrocentric", "selfcentric"),
    }
    axis_icons = {"axis1": "🔑", "axis2": "🤝", "axis3": "🌐"}

    for axis_id, (axis_name, pole_a, pole_b) in axis_names.items():
        dom = state.get_dominant(axis_id)
        counts = state.signals.get(axis_id, {})
        summary_text = templates.get(axis_id, {}).get(dom, "")
        count_a = counts.get(pole_a, 0)
        count_b = counts.get(pole_b, 0)
        label = dom.replace("_", "-")
        print(f"  {axis_icons[axis_id]} {BOLD}{axis_name}{RESET}  {DIM}({label}){RESET}")
        print(f"     {summary_text}")
        print()

    print(f"  {DIM}─────────────────────────────────────────{RESET}")
    print()
    slow_print("  " + "You came to the end of the day and stopped to look at it.", colour=WHITE)
    slow_print("  " + "That already puts you in rare company.", colour=WHITE)
    print()
    input(f"  {DIM}Press Enter to close...{RESET}")

def render_end(node: dict, state: ReflectionState):
    clear()
    print()
    print()
    slow_print("  " + node["text"], delay=0.04, colour=CYAN + BOLD)
    print()
    print()
    time.sleep(0.5)

# ─────────────────────────────────────────────
# Main walk engine
# ─────────────────────────────────────────────

RENDERERS = {
    "start":      render_start,
    "question":   render_question,
    "decision":   render_decision,
    "reflection": render_reflection,
    "bridge":     render_bridge,
    "summary":    render_summary,
    "end":        render_end,
}

def walk_tree(tree: dict, state: ReflectionState, silent: bool = False):
    current_id = "START"

    while current_id:
        node = tree.get(current_id)
        if not node:
            print(f"[ERROR] Node not found: {current_id}")
            break

        node_type = node["type"]
        renderer = RENDERERS.get(node_type)

        if not renderer:
            print(f"[WARN] Unknown node type: {node_type}, skipping.")
            current_id = node.get("target")
            continue

        # Call renderer
        result = renderer(node, state)

        # Determine next node
        if node_type == "decision":
            current_id = result          # renderer returns target id
        elif node_type == "question":
            current_id = node.get("target")
        elif node_type == "end":
            current_id = None            # session over
        else:
            current_id = node.get("target")

    if silent:
        print("\n[DEBUG] Final state:")
        print(json.dumps({
            "answers": state.answers,
            "signals": state.signals,
            "dominant": {
                "axis1": state.get_dominant("axis1"),
                "axis2": state.get_dominant("axis2"),
                "axis3": state.get_dominant("axis3"),
            }
        }, indent=2))

# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Daily Reflection Tree Agent")
    parser.add_argument("--tree", default=None,
                        help="Path to reflection-tree.json (default: auto-detect)")
    parser.add_argument("--silent", action="store_true",
                        help="Suppress slow-print; dump state at end (for testing)")
    args = parser.parse_args()

    # Auto-detect tree path
    if args.tree:
        tree_path = args.tree
    else:
        candidates = [
            Path(__file__).parent / "tree" / "reflection-tree.json",
            Path(__file__).parent / "reflection-tree.json",
            Path("tree/reflection-tree.json"),
            Path("reflection-tree.json"),
        ]
        tree_path = next((str(p) for p in candidates if p.exists()), None)
        if not tree_path:
            print("ERROR: Could not find reflection-tree.json. Use --tree <path>.")
            sys.exit(1)

    try:
        tree = load_tree(tree_path)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"ERROR loading tree: {e}")
        sys.exit(1)

    state = ReflectionState()

    try:
        walk_tree(tree, state, silent=args.silent)
    except KeyboardInterrupt:
        print(f"\n\n  {DIM}Session ended early. See you tomorrow.{RESET}\n")
        sys.exit(0)

if __name__ == "__main__":
    main()