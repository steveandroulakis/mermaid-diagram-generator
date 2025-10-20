#!/usr/bin/env python3
"""Example script demonstrating the Mermaid diagram generator."""

from mermaid_diagram_generator.diagram_builder import DiagramBuilder


def main() -> None:
    """Run the example diagram generation."""
    # Create a simple diagram
    builder = DiagramBuilder(title="Little Women")

    # Create family members
    meg = builder.add_node("Meg")
    jo = builder.add_node("Jo")
    beth = builder.add_node("Beth")
    amy = builder.add_node("Amy")
    robert = builder.add_node("Robert March")

    # Create family relationships
    builder.add_link(robert, meg)
    builder.add_link(robert, jo)
    builder.add_link(robert, beth)
    builder.add_link(robert, amy)

    # Print the Mermaid syntax
    print("Mermaid Diagram Syntax:")
    print(builder.render())
    print()

    # Save as PNG image
    png_file = builder.save_image("little_women.png", format="png")
    print(f"PNG diagram saved to: {png_file}")

    # Save as SVG image
    svg_file = builder.save_image("little_women.svg", format="svg")
    print(f"SVG diagram saved to: {svg_file}")


if __name__ == "__main__":
    main()
