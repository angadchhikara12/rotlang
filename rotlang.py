import json
import re
import os

# -----------------------------
# LOAD LANGUAGE PACK
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(BASE_DIR, "rotlang.json")

with open(JSON_PATH, "r", encoding="utf-8") as f:
    RULES = json.load(f)


# -----------------------------
# TOKENIZER
# -----------------------------
def tokenize(code):
    return re.findall(r'"[^"]*"|\w+|[^\s]', code)


# -----------------------------
# TRANSLATION LAYER
# -----------------------------
def translate(tokens):
    return [RULES.get(t, t) for t in tokens]


# -----------------------------
# EXPRESSION EVALUATOR (basic)
# -----------------------------
def eval_expr(expr, env):
    expr = expr.strip()

    if expr.isdigit():
        return int(expr)

    if expr.startswith('"') and expr.endswith('"'):
        return expr[1:-1]

    if expr in env:
        return env[expr]

    return expr


# -----------------------------
# ENVIRONMENT
# -----------------------------
class Env:
    def __init__(self):
        self.vars = {}


# -----------------------------
# PARSER + EXECUTOR
# -----------------------------
def execute(lines, env):
    i = 0

    while i < len(lines):
        line = lines[i]
        tokens = translate(tokenize(line))

        # ---------------- PRINT ----------------
        if tokens and tokens[0] == "print":
            value = " ".join(tokens[1:])
            value = eval_expr(value, env.vars)
            print(value)

        # ---------------- ASSIGN ----------------
        elif "=" in tokens:
            idx = tokens.index("=")
            name = tokens[idx - 1]
            value = eval_expr(" ".join(tokens[idx + 1:]), env.vars)
            env.vars[name] = value

        i += 1


# -----------------------------
# MAIN RUNNER
# -----------------------------
def run(code):
    lines = [l for l in code.split("\n") if l.strip()]
    env = Env()
    execute(lines, env)