import argparse
import os
import sys
from pathlib import Path
from .plot import generate_images
from .diff import create_diffs

def main():
    parser = argparse.ArgumentParser(description="KiCad Visual Diff Tool")
    parser.add_argument("old_version", type=str, help="Path to the old KiCad file/project")
    parser.add_argument("new_version", type=str, help="Path to the new KiCad file/project")
    parser.add_argument("-o", "--output", type=str, default="diff_output", help="Output directory for diff images")
    parser.add_argument("--kicad-path", type=str, default=r"C:\Program Files\KiCad\9.0\bin", help="Path to KiCad bin directory")
    parser.add_argument("--dpi", type=int, default=300, help="DPI for generated images")
    
    args = parser.parse_args()
    
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Comparing {args.old_version} and {args.new_version}")
    
    # Generate images for both versions
    old_images = generate_images(args.old_version, output_dir / "old", args.kicad_path, dpi=args.dpi)
    new_images = generate_images(args.new_version, output_dir / "new", args.kicad_path, dpi=args.dpi)
    
    # Diff images
    create_diffs(old_images, new_images, output_dir)
    
    print(f"Diffs saved to {output_dir}")

if __name__ == "__main__":
    main()
