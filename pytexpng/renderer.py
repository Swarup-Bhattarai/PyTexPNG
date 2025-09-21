import io
import matplotlib.pyplot as plt
from PIL import Image
import pyperclip
from .converter import to_latex

def to_image(expr_str: str, output="png", fontsize=20, save=None):
    """
    Render a math expression into PNG or SVG.
        - If save is a filename -> saves to file.
        - If save is None -> copies image to clipboard.

    Parameters:
        expr_str : str
            Input expression/equation (Python syntax).
        output : str
            "png" or "svg".
        fontsize : int
            Font size for rendering.
        save : str or None
            Filename to save. If None, image goes to clipboard.
    """
    latex_str = to_latex(expr_str)

    # Create figure
    fig = plt.figure(figsize=(0.01, 0.01))
    plt.text(0.5, 0.5, f"${latex_str}$", fontsize=fontsize,
             ha="center", va="center")
    plt.axis("off")

    if save:
        # Save to file
        plt.savefig(save, dpi=300, bbox_inches="tight",
                    pad_inches=0.05, transparent=True, format=output)
        print(f"Saved {output.upper()} to {save}")
    else:
        # Save to memory
        buf = io.BytesIO()
        plt.savefig(buf, dpi=300, bbox_inches="tight",
                    pad_inches=0.05, transparent=True, format=output)
        buf.seek(0)

        if output == "png":
            # Copy PNG to clipboard
            img = Image.open(buf)
            
            try:
                import win32clipboard
                from io import BytesIO

                output_buf = BytesIO()
                img.convert("RGB").save(output_buf, "BMP")
                data = output_buf.getvalue()[14:]
                output_buf.close()

                win32clipboard.OpenClipboard()
                win32clipboard.EmptyClipboard()
                win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
                win32clipboard.CloseClipboard()
                print("PNG copied to clipboard")
            except ImportError:
                print("pywin32 not installed; cannot copy image to clipboard")
        else:
            print("Clipboard copy is only supported for PNG")

    plt.close(fig)
