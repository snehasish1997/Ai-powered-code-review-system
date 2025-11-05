import ast, re, black
from radon.complexity import cc_visit
from radon.raw import analyze as raw_analyze

def analyze_code(code, filename="uploaded_code.py"):
    report = {"filename": filename}
    try:
        tree = ast.parse(code)
    except Exception as e:
        return {"error": str(e)}
    report["todos"] = [l for l in code.splitlines() if "TODO" in l or "FIXME" in l]
    report["cyclomatic"] = [{"name": b.name, "complexity": b.complexity} for b in cc_visit(code)]
    return report

def generate_ai_review(code, filename="uploaded_code.py", api_key=None):
    return "AI review not implemented in this lightweight version."
