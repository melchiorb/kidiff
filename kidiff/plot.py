import os
import subprocess
import sys
from pathlib import Path
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPM

def generate_images(input_path, output_dir, kicad_bin, dpi=300):
    """
    Generates PNG images from a KiCad schematic or PCB file.
    Returns a list of (name, path) tuples for the generated images.
    """
    input_path = Path(input_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    kicad_cli = Path(kicad_bin) / "kicad-cli.exe"
    if not kicad_cli.exists():
        raise FileNotFoundError(f"kicad-cli not found at {kicad_cli}")
    
    generated_files = []
    
    if input_path.suffix == ".kicad_sch":
        # Export Schematic
        cmd = [str(kicad_cli), "sch", "export", "svg", "-o", str(output_dir), str(input_path)]
        print(f"Running: {' '.join(cmd)}")
        subprocess.run(cmd, check=True, capture_output=True)
        
        # Convert SVGs to PNGs
        # Match files and assign keys
        # Pattern: stem.svg or stem-pageN.svg
        input_stem = input_path.stem
        for svg_file in output_dir.glob("*.svg"):
            png_file = svg_file.with_suffix(".png")
            convert_svg_to_png(svg_file, png_file, dpi=dpi)
            
            # Determine key
            name = svg_file.stem
            if name == input_stem:
                key = "Page 1"
            elif name.startswith(input_stem):
                # Extract suffix
                suffix = name[len(input_stem):].strip("-")
                key = suffix if suffix else "Page 1"
            else:
                key = name
                
            generated_files.append((key, png_file))
            
    elif input_path.suffix == ".kicad_pcb":
        # Export PCB
        layers = ["F.Cu", "B.Cu", "F.Silkscreen", "B.Silkscreen", "Edge.Cuts"]
        
        cmd = [str(kicad_cli), "pcb", "export", "svg", "--mode-multi", "-o", str(output_dir), "--layers", ",".join(layers), "--page-size-mode", "2", str(input_path)]
        
        print(f"Running: {' '.join(cmd)}")
        subprocess.run(cmd, check=True, capture_output=True)
        
        input_stem = input_path.stem
        for svg_file in output_dir.glob("*.svg"):
            png_file = svg_file.with_suffix(".png")
            convert_svg_to_png(svg_file, png_file, dpi=dpi)
            
            # Determine key (Layer name)
            # Pattern: stem-Layer.svg
            name = svg_file.stem
            if name.startswith(input_stem):
                suffix = name[len(input_stem):].strip("-")
                key = suffix if suffix else name
            else:
                key = name
                
            generated_files.append((key, png_file))
            
    else:
        print(f"Unsupported file type: {input_path.suffix}")
        
    return generated_files

def convert_svg_to_png(svg_path, png_path, dpi=300):
    """
    Converts an SVG file to a PNG file.
    """
    try:
        drawing = svg2rlg(str(svg_path))
        renderPM.drawToFile(drawing, str(png_path), fmt="PNG", dpi=dpi)
    except Exception as e:
        print(f"Failed to convert {svg_path} to PNG: {e}")
