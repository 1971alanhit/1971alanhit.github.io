import fitz  # pymupdf
import sys

pdf_path = r"C:\Users\Administrator\Desktop\罗奇堡装修图纸 Model (1).pdf"
doc = fitz.open(pdf_path)
print(f"Pages: {len(doc)}")

for page_num in range(len(doc)):
    page = doc[page_num]
    # Render at high resolution
    mat = fitz.Matrix(3, 3)  # 3x zoom = ~259 DPI
    pix = page.get_pixmap(matrix=mat)
    output_path = rf"C:\Users\Administrator\.openclaw\workspace\floorplan_page{page_num+1}.png"
    pix.save(output_path)
    print(f"Saved page {page_num+1}: {output_path}")

doc.close()
print("Done")
