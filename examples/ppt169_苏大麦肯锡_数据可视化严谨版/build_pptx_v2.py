
import os
import glob
from pptx import Presentation
from pptx.util import Inches
import cairosvg

# Config
SVG_DIR = 'svg_final'
OUTPUT_PPTX = 'ppt169_苏大麦肯锡_数据可视化严谨版_final_v2.pptx'
# Standard 16:9 PowerPoint size is 13.333 x 7.5 inches
SLIDE_WIDTH = Inches(13.333333333333334)
SLIDE_HEIGHT = Inches(7.5)

def create_pptx():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    
    # Get SVGs sorted
    svg_files = sorted(glob.glob(os.path.join(SVG_DIR, "*.svg")))
    
    if not svg_files:
        print("No SVG files found!")
        return

    print(f"Found {len(svg_files)} SVG files.")

    for svg_file in svg_files:
        print(f"Processing {svg_file}...")
        
        # Convert SVG to PNG
        # SVG -> PNG text replacement might be tricky if fonts are missing, 
        # but since we generated SVGs with standard fonts/outlined, it should be okay.
        # We output to a temporary png file
        png_file = svg_file.replace('.svg', '.temp.png')
        
        try:
            # Scale 2.0 ensures better quality 
            cairosvg.svg2png(url=svg_file, write_to=png_file, output_width=2560, output_height=1440)
        except Exception as e:
            print(f"Error converting {svg_file}: {e}")
            continue
            
        # Add slide
        # 6 is usually a blank layout
        if len(prs.slide_layouts) > 6:
            blank_slide_layout = prs.slide_layouts[6]
        else:
            blank_slide_layout = prs.slide_layouts[-1] # Fallback
            
        slide = prs.slides.add_slide(blank_slide_layout)
        
        # Add image filling the slide
        slide.shapes.add_picture(png_file, 0, 0, width=SLIDE_WIDTH, height=SLIDE_HEIGHT)
        
        # Cleanup PNG
        try:
            os.remove(png_file)
        except:
            pass

    prs.save(OUTPUT_PPTX)
    print(f"Presentation saved to {OUTPUT_PPTX}")

if __name__ == "__main__":
    create_pptx()
