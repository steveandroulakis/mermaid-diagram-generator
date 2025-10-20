# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A lightweight Python package for creating Mermaid diagrams programmatically with type-safe APIs. The package wraps `python_mermaid` to provide a builder pattern interface and includes image export capabilities via the mermaid.ink API.

## Core Architecture

### Module Structure

- `mermaid_diagram_generator/diagram_builder.py` - Core functionality with `DiagramBuilder` class
  - Uses builder pattern to construct diagrams incrementally
  - Maintains internal lists of `Node` and `Link` objects from `python_mermaid.diagram`
  - `add_node()` supports multiple shapes (rhombus, stadium-shape, round-edge, etc.)
  - `add_link()` supports optional labels on edges (e.g., "Yes"/"No")
  - `add_style()` applies custom fill colors to nodes
  - `render()` method returns Mermaid syntax as string with styles appended
  - `save_image()` method uses `mermaid-py` to render PNG/SVG via mermaid.ink API
  - Node ID sanitization removes special characters to prevent Mermaid syntax errors

- `main.py` - Example script demonstrating basic API usage with Little Women family tree

- `ai_sa_flowchart.py` - Complex example demonstrating advanced features (shapes, labels, styling) with AI SA decision flowchart

- `create_highres_png.py` - Utility for converting SVG to high-resolution PNG using Playwright
  - Uses headless Chromium to properly render SVG with HTML text elements
  - Extracts viewBox dimensions for tight cropping
  - Configurable scale factor (default 3.0x)

### Key Design Patterns

- **Builder Pattern**: `DiagramBuilder` accumulates nodes and links, then builds `MermaidDiagram` on demand
- **Wrapper Design**: Provides type-safe interface over `python_mermaid` library (which lacks type stubs)
- **External Rendering**: Uses mermaid.ink API for image generation (no Node.js dependencies)
- **Browser-based High-Res Conversion**: Uses Playwright for high-quality PNG output with proper text rendering

## Development Commands

### Running Examples

```bash
# Basic example - Little Women family tree
uv run python main.py

# Complex example - AI SA decision flowchart with shapes, labels, and styling
uv run python ai_sa_flowchart.py

# Generate high-resolution PNG from existing SVG
uv run python create_highres_png.py
```

### Testing

```bash
# Run all tests
uv run pytest tests/ -v

# Run with coverage
uv run pytest tests/ --cov=mermaid_diagram_generator

# Run a single test file
uv run pytest tests/test_diagram_builder.py -v

# Run a specific test
uv run pytest tests/test_diagram_builder.py::TestDiagramBuilder::test_save_image_png -v
```

### Type Checking

```bash
# Check main package
uv run mypy mermaid_diagram_generator/ --strict

# Check all Python files including scripts
uv run mypy mermaid_diagram_generator/ create_highres_png.py --strict
```

Note: `python_mermaid`, `mermaid`, and `playwright` imports are configured in `pyproject.toml` to ignore missing type stubs.

### Linting and Formatting

```bash
# Check code style
uv run ruff check .

# Format code
uv run ruff format .

# Run both
uv run ruff check . && uv run ruff format .
```

### Full Quality Check Pipeline

```bash
uv run ruff check . && \
uv run ruff format . && \
uv run mypy mermaid_diagram_generator/ --strict && \
uv run pytest tests/ -v
```

## Type Checking Configuration

- Project runs mypy in `--strict` mode (configured in `pyproject.toml`)
- All code must have complete type hints with no `Any` types
- External libraries `python_mermaid`, `mermaid`, and `playwright` have `ignore_missing_imports = true` overrides

## Testing Notes

- Uses `pytest` with 33 tests covering all `DiagramBuilder` functionality
- Tests organized into classes by feature area:
  - `TestDiagramBuilder` - Core functionality (12 tests)
  - `TestCreateFamilyDiagram` - Example function (3 tests)
  - `TestDiagramBuilderNodeShapes` - Shape support (3 tests)
  - `TestDiagramBuilderLinkLabels` - Link labels (2 tests)
  - `TestDiagramBuilderStyling` - Node styling (4 tests)
  - `TestNodeIdSanitization` - ID sanitization (4 tests)
  - `TestCreateAiSaDecisionFlowchart` - Complex example (5 tests)
- Tests include PNG/SVG image generation verification using `tmp_path` fixture
- Tests verify both the Mermaid syntax output and actual image file creation
- Image tests check file existence, correct extension, and non-zero file size

## Dependencies

- `python-mermaid>=0.1.6` - Provides `Node`, `Link`, and `MermaidDiagram` classes with shape support
- `mermaid-py>=0.8.0` - Provides `Mermaid` class for rendering to PNG/SVG via mermaid.ink API
- `playwright>=1.55.0` - Used by `create_highres_png.py` for browser-based SVG to high-res PNG conversion
- Development tools: `pytest`, `mypy`, `ruff` managed via uv dependency groups

## Python Version

Requires Python >= 3.13 (specified in `pyproject.toml`)

## High-Resolution PNG Generation

The `create_highres_png.py` script addresses a limitation of the mermaid.ink API, which produces relatively low-resolution PNGs (~784px width). For high-quality output suitable for documents:

1. Generate the flowchart to SVG using `DiagramBuilder`
2. Use `create_highres_png.py` to convert SVG to high-res PNG via Playwright
3. The script uses headless Chromium to properly render SVG with embedded HTML text elements
4. Output is tightly cropped to content using viewBox dimensions
5. Default scale factor is 3.0x but can be adjusted in the script

**Why Playwright?**: The SVG files from mermaid.ink use `<foreignObject>` with HTML for text rendering, which standard SVG converters (rsvg-convert, ImageMagick, CairoSVG) cannot handle properly. Playwright renders the SVG in a real browser, ensuring all text and styling appears correctly.

**System Requirements**: Requires `brew install librsvg` for optimal SVG support, though Playwright handles the actual conversion.
