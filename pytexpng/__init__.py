from .converter import to_latex
from .renderer import to_image

# Keeping backward compatibility for test
def to_png(expr_str: str, filename="equation.png", fontsize=20):
    """Backward-compatible alias for to_image(..., output='png')"""
    return to_image(expr_str, output="png", save=filename, fontsize=fontsize)

__all__ = ["to_latex", "to_image"]
