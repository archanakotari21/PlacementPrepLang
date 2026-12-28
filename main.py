"""PlacementPrepLang interpreter. Run python3 main.py --help."""
import argparse
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(next((ROOT / "wheels").glob("antlr4_python3_runtime-*.whl"))))
from antlr4 import InputStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener
from PlacementPrepLangLexer import PlacementPrepLangLexer
from PlacementPrepLangParser import PlacementPrepLangParser
from PlacementPrepLangVisitor import PlacementPrepLangVisitor


class InputError(ValueError):
    pass


class StopOnError(ErrorListener):
    def syntaxError(self, recognizer, symbol, line, column, msg, error):
        kind = "Lexical" if isinstance(recognizer, PlacementPrepLangLexer) else "Syntax"
        raise InputError(f"{kind} error at {line}:{column+1} — {msg}")


def fail(token, message):
    raise InputError(f"Semantic error at {token.line}:{token.column+1} — {message}")


def name(node):
    value = node.getText()[1:-1].strip()
    if not value:
        fail(node.symbol, "Names and skills cannot be blank")
    return value


def number(field, maximum):
    token = field.NUM().symbol
    value = Decimal(token.text)
    if maximum is None:
        if value < 0 or '.' in token.text:
            fail(token, "Backlogs must be a non-negative integer")
    elif not 0 <= value <= maximum:
        fail(token, f"{field.start.text} must be between 0 and {maximum}")
    return value


class Evaluator(PlacementPrepLangVisitor):
    def __init__(self):
        self.companies = {}
        self.students = {}

    def register(self, table, node, fields):
        key = name(node)
        if key in table:
            fail(node.symbol, f"Duplicate declaration of {key}")
        values = [number(f, m) for f, m in zip(fields[:4], (10, None, 100, 100))]
        skills = {}
        for item in fields[4].skillList().STRING():
            skill = name(item)
            skills[skill.casefold()] = skill
        table[key] = values, skills

    def visitCompany(self, c):
        self.register(self.companies, c.STRING(), (c.minCgpa(), c.maxBacklogs(),
                      c.minTenth(), c.minTwelfth(), c.requiredSkills()))

    def visitStudent(self, s):
        self.register(self.students, s.STRING(), (s.cgpa(), s.backlogs(),
                      s.tenth(), s.twelfth(), s.skills()))

    def visitCheck(self, ctx):
        student, company = map(name, ctx.STRING())
        if student not in self.students:
            fail(ctx.STRING(0).symbol, f"Unknown student {student}")
        if company not in self.companies:
            fail(ctx.STRING(1).symbol, f"Unknown company {company}")
        scores, known = self.students[student]
        limits, required = self.companies[company]
        checks = []
        for label, actual, limit in zip(("CGPA", "Backlogs", "Class 10 (%)", "Class 12 (%)"), scores, limits):
            upper = label == "Backlogs"
            passed = actual <= limit if upper else actual >= limit
            checks.append((passed, f"{label}: {actual} ({'maximum' if upper else 'minimum'} {limit})"))
        missing = [v for k, v in required.items() if k not in known]
        checks.append((not missing, "Missing skills: " + ", ".join(missing) if missing else "All required skills present"))
        decision = "ELIGIBLE" if all(ok for ok, _ in checks) else "INELIGIBLE"
        return "\n".join([f"{student} / {company} — {decision}"] +
                         [("PASS  " if ok else "FAIL  ") + text for ok, text in checks])

    def visitProgram(self, ctx):
        for declaration in ctx.company() + ctx.student():
            self.visit(declaration)
        return "\n\n".join(self.visit(check) for check in ctx.check())


def run(source, tree=False):
    lexer = PlacementPrepLangLexer(InputStream(source))
    parser = PlacementPrepLangParser(CommonTokenStream(lexer))
    for component in (lexer, parser):
        component.removeErrorListeners()
        component.addErrorListener(StopOnError())
    root = parser.program()
    result = Evaluator().visit(root)
    if tree:
        result += "\n\nParse tree\n" + root.toStringTree(recog=parser)
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", nargs="?", type=Path, default=ROOT / "examples/eligible.ppl")
    cli.add_argument("--tree", action="store_true", help="Print the ANTLR parse tree")
    args = cli.parse_args()
    try:
        print(run(args.file.read_text(encoding="utf-8"), args.tree))
    except (InputError, OSError, UnicodeError) as exc:
        cli.exit(1, str(exc) + "\n")
