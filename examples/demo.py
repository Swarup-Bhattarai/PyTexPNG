from pytexpng import to_latex, to_image, to_png

expr = "sin(x)/x"

# LaTeX string
print("LaTeX:", to_latex(expr))

# PNG (via new API)
to_image(expr, output="png", save="sinc.png")

# SVG
to_image(expr, output="svg", save="sinc.svg")

# PNG (clipboard only)
to_image(expr, output="png", save=None)
