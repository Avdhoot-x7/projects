from PIL import Image
from pptx import Presentation
from pptx.util import Inches
import os

slides_dir = r"C:\Users\avdho\.minimax-agent\projects\10\slides"
slides_files = [
    "slide_06_architecture.png",
    "slide_07_llm_judge.png", 
    "slide_08_human_audit.png",
    "slide_09_eu_act.png",
    "slide_10_heatmap.png"
]

# Create PPTX presentation
prs = Presentation()
prs.slide_width = Inches(16)
prs.slide_height = Inches(9)

# Add each slide image to PPTX
for slide_file in slides_files:
    slide_path = os.path.join(slides_dir, slide_file)
    
    # Add blank slide
    blank_slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(blank_slide_layout)
    
    # Add image to fill the slide
    left = Inches(0)
    top = Inches(0)
    slide.shapes.add_picture(slide_path, left, top, width=prs.slide_width, height=prs.slide_height)

# Save PPTX
pptx_path = os.path.join(slides_dir, "Golden68_Slides_6-10.pptx")
prs.save(pptx_path)
print(f"PPTX created: {pptx_path}")

# Create PDF using PIL
images = []
for slide_file in slides_files:
    slide_path = os.path.join(slides_dir, slide_file)
    img = Image.open(slide_path).convert('RGB')
    images.append(img)

pdf_path = os.path.join(slides_dir, "Golden68_Slides_6-10.pdf")
images[0].save(pdf_path, save_all=True, append_images=images[1:], quality=95, optimize=True)
print(f"PDF created: {pdf_path}")

print("\nSlide compilation complete!")
print(f"Total slides: {len(slides_files)}")
