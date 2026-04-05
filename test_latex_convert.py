
import sys
from sympy import Eq, latex
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

trans = standard_transformations + (implicit_multiplication_application,)

def easyocr_to_latex(text: str) -> str:
    try:
        if '=' in text:
            lhs, rhs = text.split('=', 1)
            parsed_lhs = parse_expr(lhs.strip(), transformations=trans)
            parsed_rhs = parse_expr(rhs.strip(), transformations=trans)
            return f"{latex(parsed_lhs)} = {latex(parsed_rhs)}"
        else:
            parsed = parse_expr(text.strip(), transformations=trans)
            return latex(parsed)
    except Exception as e:
        return text

tests = [
    "x^2 + 5x + 6 = 0",
    "int x^2 dx",
    "x_1 + x_2 = 5",
    "sqrt(x) + 2 = y"
]

for t in tests:
    print(f"Input: {t}")
    print(f"LaTeX: {easyocr_to_latex(t)}\n")
