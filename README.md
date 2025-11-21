# KiCad Visual Diff Tool

A Python tool to create visual diffs between two versions of KiCad schematics (`.kicad_sch`) or PCBs (`.kicad_pcb`).

## Features
- Supports KiCad 9.0 (configurable path).
- Exports Schematics and PCBs to SVG, converts to PNG.
- Generates visual diff images:
  - **Red**: Content present in New but not Old (Added).
  - **Green**: Content present in Old but not New (Deleted).
  - **Yellow/Black**: Common content.

## Installation
1. Ensure KiCad 9.0 is installed.
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the tool from the command line:

```bash
python -m kidiff.main path/to/old_file.kicad_sch path/to/new_file.kicad_sch
```

### Arguments
- `old_version`: Path to the old file.
- `new_version`: Path to the new file.
- `--output`, `-o`: Output directory for diff images (default: `diff_output`).
- `--kicad-path`: Path to KiCad binaries (default: `C:\Program Files\KiCad\9.0\bin`).

### Example
```bash
python -m kidiff.main old/board.kicad_pcb new/board.kicad_pcb -o diffs
```

## Output
The tool will generate:
- `diffs/old/*.png`: Images from the old version.
- `diffs/new/*.png`: Images from the new version.
- `diffs/diff_*.png`: Visual diff images.
