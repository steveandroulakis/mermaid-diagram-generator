#!/usr/bin/env python3
"""Convert the SVG flowchart to a high-resolution PNG using Playwright."""

from pathlib import Path

from playwright.sync_api import sync_playwright


def svg_to_png_highres(svg_path: str, png_path: str, scale: float = 3.0) -> None:
    """Convert SVG to high-resolution PNG using headless browser.

    Args:
        svg_path: Path to input SVG file
        png_path: Path to output PNG file
        scale: Scale factor for resolution (default 3.0 for high quality)
    """
    svg_file = Path(svg_path).absolute()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Load the SVG file with longer timeout
        page.goto(f"file://{svg_file}", wait_until="domcontentloaded", timeout=60000)

        # Wait a bit for any fonts to load
        page.wait_for_timeout(2000)

        # Get the SVG element
        svg_element = page.locator("svg").first

        # Get the viewBox to determine actual content dimensions
        view_box = svg_element.get_attribute("viewBox")
        if view_box:
            # Parse viewBox: "minX minY width height"
            parts = view_box.split()
            content_width = float(parts[2])
            content_height = float(parts[3])

            # Set viewport to content size scaled up
            width = int(content_width * scale)
            height = int(content_height * scale)
            page.set_viewport_size({"width": width, "height": height})

            # Take screenshot of the SVG element with tight crop
            svg_element.screenshot(path=png_path)

            print(f"High-resolution PNG created: {png_path}")
            print(f"Resolution: {width} x {height} pixels (cropped to content)")
        else:
            print("Error: Could not determine SVG viewBox")

        browser.close()


if __name__ == "__main__":
    svg_to_png_highres("ai_sa_flowchart.svg", "ai_sa_flowchart_highres.png", scale=3.0)
