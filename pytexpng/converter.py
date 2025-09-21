import sympy as sp
from sympy.printing.latex import latex

def to_latex(expr_str: str) -> str:
    """
    Convert Python-like expression/equation to LaTeX.
    Supports '=' by converting to sympy.Eq.
    """
    if "=" in expr_str:
        lhs, rhs = expr_str.split("=")
        expr = sp.Eq(sp.sympify(lhs.strip()), sp.sympify(rhs.strip()))
    else:
        expr = sp.sympify(expr_str)

    return latex(expr)
