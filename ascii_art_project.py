import os
from PIL import Image
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

symbols = "@#%*+=-:. "
output_width = 90

def resize_image(img, new_width):
    w, h = img.size
    ratio = h / w
    new_height = int(new_width * ratio * 0.60)
    return img.resize((new_width, new_height))

def pixel_to_char(pixel):
    step = 256 // len(symbols)
    index = pixel // step
    return symbols[min(index, len(symbols) - 1)]

def generate_ascii(path):
    img = Image.open(path)
    img = resize_image(img, output_width)
    img = img.convert("L")

    pixels = img.getdata()
    width, height = img.size
    ascii_lines = []
    k = 0

    for _ in range(height):
        line = ""
        for _ in range(width):
            line += pixel_to_char(pixels[k])
            k += 1
        print(line)
        ascii_lines.append(line)

    return ascii_lines

def save_as_pdf(lines):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate("ascii_art_output.pdf", pagesize=A4)
    content = [Paragraph("<b>ASCII Art Output</b>", styles["Title"]), Spacer(1, 12)]

    for line in lines:
        content.append(
            Paragraph(f"<font face='Courier'>{line}</font>", styles["BodyText"])
        )

    doc.build(content)
    print("\nPDF saved as ascii_art_output.pdf")

def find_image():
    for f in os.listdir():
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            return f
    return None

image = find_image()

if image is None:
    print("❌ No image file found.")
else:
    print(f"✅ Using image: {image}")
    ascii = generate_ascii(image)
    save_as_pdf(ascii)
