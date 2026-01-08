# Visual Difference Engine (VDE)

A specialized tool for visual regression testing and document comparison that performs granular comparison between two PDF files and outputs a marked-up PDF highlighting every addition and deletion.

## Features

- **Character-Level Text Comparison**: Highlights precise text changes at the character level
- **Visual Diagram Comparison**: Detects changes in diagrams, charts, and images using pixel-level or feature-based methods
- **Smart Layout Analysis**: Automatically segments pages into text and graphical zones
- **Configurable Highlighting**: Customizable colors and transparency for additions/deletions
- **Summary Reports**: Generates comprehensive statistics of all changes
- **High-Quality Output**: 300 DPI rendering ensures no detail is lost

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Install Dependencies

```bash
cd c:\Users\rautp\Documents\python\pdf-diff
pip install -r requirements.txt
```

### Additional Requirements

For OCR functionality (optional), install Tesseract:
- **Windows**: Download from https://github.com/UB-Mannheim/tesseract/wiki
- **Linux**: `sudo apt-get install tesseract-ocr`
- **macOS**: `brew install tesseract`

## Quick Start

### Basic Usage

```bash
python main.py --baseline old.pdf --revised new.pdf --output diff.pdf
```

### With Custom Settings

```bash
python main.py --baseline old.pdf --revised new.pdf --output diff.pdf \
  --dpi 300 \
  --alpha 0.4 \
  --method pixel \
  --grayscale
```

### Using Configuration File

```bash
python main.py --baseline old.pdf --revised new.pdf --output diff.pdf \
  --config config.yaml
```

## Command-Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--baseline`, `-a` | Path to baseline PDF (PDF A) | Required |
| `--revised`, `-b` | Path to revised PDF (PDF B) | Required |
| `--output`, `-o` | Path for output PDF | Required |
| `--config`, `-c` | Path to configuration file | None |
| `--dpi` | Rasterization DPI | 300 |
| `--alpha` | Highlight transparency (0-1) | 0.35 |
| `--method` | Comparison method: `pixel` or `feature` | pixel |
| `--grayscale` | Convert base to grayscale | False |
| `--no-summary` | Skip summary page | False |
| `--no-optimize` | Skip PDF optimization | False |

## Configuration

Edit `config.yaml` to customize default settings:

```yaml
# Rendering Settings
rendering:
  dpi: 300
  image_format: "PNG"

# Color Scheme
colors:
  addition: "#00FF00"  # Green
  deletion: "#FF0000"  # Red
  alpha: 0.35

# Comparison Settings
comparison:
  method: "pixel"  # or "feature"
  pixel_threshold: 10
  feature_threshold: 0.7
  min_change_area: 100

# Output Settings
output:
  grayscale_base: false
  optimize_pdf: true
  include_summary: true
```

## How It Works

### Phase 1: Pre-Processing & Segmentation

1. **Rasterization**: Converts every page of both PDFs to images at 300 DPI
2. **Layout Analysis**: Uses object detection to identify text zones and graphical zones
3. **Text Extraction**: Extracts text with precise bounding box coordinates

### Phase 2: Comparison Logic

1. **Textual Diff**: 
   - Performs character-level comparison using Python's difflib
   - Deletions highlighted in **Red**
   - Additions highlighted in **Green**

2. **Visual/Diagram Diff**:
   - **Pixel Method**: Fast pixel-level subtraction using OpenCV
   - **Feature Method**: Robust feature matching using ORB
   - Highlights specific changed regions with bounding boxes

### Phase 3: Composition & Output

1. **Overlay Generation**: Creates transparent highlight layers (30-40% alpha)
2. **Layer Stacking**: Composites highlights onto the revised PDF
3. **PDF Synthesis**: Recompiles images into a single PDF with metadata

## Output Format

The output PDF contains:

1. **Summary Page** (optional): Statistics showing:
   - Total pages processed
   - Pages with changes
   - Number of text additions/deletions
   - Number of visual changes
   - Color legend

2. **Comparison Pages**: Each page from the revised PDF with:
   - **Green highlights**: New content (additions)
   - **Red highlights**: Removed content (deletions)
   - Semi-transparent overlays for readability

## Examples

### Example 1: Simple Text Changes

```bash
python main.py -a report_v1.pdf -b report_v2.pdf -o report_diff.pdf
```

### Example 2: Diagram-Heavy Documents

```bash
python main.py -a design_old.pdf -b design_new.pdf -o design_diff.pdf \
  --method feature \
  --alpha 0.3
```

### Example 3: High-Contrast Output

```bash
python main.py -a doc_a.pdf -b doc_b.pdf -o doc_diff.pdf \
  --grayscale \
  --alpha 0.5
```

## Python API

You can also use VDE programmatically:

```python
from src.vde import compare_pdfs

stats = compare_pdfs(
    pdf_a_path='baseline.pdf',
    pdf_b_path='revised.pdf',
    output_path='diff.pdf',
    config_path='config.yaml'  # Optional
)

print(f"Pages with changes: {stats['pages_with_changes']}")
print(f"Text additions: {stats['text_additions']}")
print(f"Text deletions: {stats['text_deletions']}")
print(f"Visual changes: {stats['visual_changes']}")
```

## Technical Architecture

```
VDE (Main Orchestrator)
├── PDFProcessor: PDF rasterization and text extraction
├── LayoutAnalyzer: Zone segmentation (text vs diagrams)
├── TextComparator: Character-level text diff
├── VisualComparator: Pixel/feature-based visual diff
├── OverlayGenerator: Highlight layer creation
└── PDFSynthesizer: Output PDF generation
```

## Limitations and Known Issues

1. **Font Rendering**: Minor font rendering differences between PDFs may cause false positives
2. **Large Files**: Very large PDFs (100+ pages) may require significant memory
3. **Complex Layouts**: Highly complex layouts with overlapping elements may affect zone detection
4. **Scanned PDFs**: Works best with digital PDFs; scanned PDFs may require OCR preprocessing
5. **Color Accuracy**: Color changes in diagrams are detected as structural changes, not color-specific

## Troubleshooting

### Issue: "Invalid PDF" Error
- Ensure PDFs are not corrupted or password-protected
- Try opening PDFs in a viewer to verify they're readable

### Issue: High Memory Usage
- Reduce DPI (e.g., `--dpi 150`)
- Process fewer pages at a time
- Enable PDF optimization (`--no-optimize` flag removed)

### Issue: False Positives in Diagrams
- Switch to feature-based comparison: `--method feature`
- Increase `pixel_threshold` in config.yaml
- Increase `min_change_area` to filter small changes

### Issue: Missing Text Changes
- Verify text is selectable in original PDFs (not images)
- Check if text extraction is working: test individual modules
- Ensure PDFs use standard fonts

## Development

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

### Project Structure

```
pdf-diff/
├── src/
│   ├── __init__.py
│   ├── vde.py                 # Main orchestrator
│   ├── pdf_processor.py       # PDF operations
│   ├── layout_analyzer.py     # Layout segmentation
│   ├── text_comparator.py     # Text comparison
│   ├── visual_comparator.py   # Visual comparison
│   ├── overlay_generator.py   # Highlight generation
│   └── pdf_synthesizer.py     # PDF output
├── tests/                     # Test suite
├── test_data/                 # Sample PDFs
├── main.py                    # CLI entry point
├── config.yaml                # Configuration
├── requirements.txt           # Dependencies
└── README.md                  # This file
```

## Contributing

Contributions are welcome! Areas for improvement:

- [ ] Support for side-by-side comparison view
- [ ] Interactive HTML output
- [ ] Batch processing multiple PDF pairs
- [ ] GUI interface
- [ ] Performance optimization for large documents
- [ ] Better handling of scanned PDFs

## License

MIT License - See LICENSE file for details

## Credits

Built with:
- [PyMuPDF](https://pymupdf.readthedocs.io/) - PDF processing
- [OpenCV](https://opencv.org/) - Image processing and comparison
- [Click](https://click.palletsprojects.com/) - CLI framework
- [difflib](https://docs.python.org/3/library/difflib.html) - Text comparison

## Support

For issues, questions, or feature requests, please open an issue on the project repository.

---

**Visual Difference Engine v1.0** - Precision PDF Comparison Tool
