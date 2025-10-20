"""Core diagram building functionality using python_mermaid."""

import re
from pathlib import Path

from mermaid import Mermaid
from python_mermaid.diagram import Link, MermaidDiagram, Node


class DiagramBuilder:
    """Builder class for creating Mermaid diagrams.

    This class provides a high-level interface for creating Mermaid diagrams
    using the python_mermaid library with proper type hints and validation.
    """

    @staticmethod
    def _sanitize_node_id(name: str) -> str:
        """Sanitize a node name to create a valid Mermaid node ID.

        Args:
            name: The node name to sanitize.

        Returns:
            A sanitized node ID safe for use in Mermaid diagrams.
        """
        # Remove <br/> tags
        sanitized = re.sub(r"<br/>", "_", name)
        # Convert to lowercase
        sanitized = sanitized.lower()
        # Replace spaces with underscores
        sanitized = sanitized.replace(" ", "_")
        # Remove or replace special characters that break Mermaid syntax
        # Keep only alphanumeric characters and underscores
        sanitized = re.sub(r"[^a-z0-9_]", "_", sanitized)
        # Remove multiple consecutive underscores
        sanitized = re.sub(r"_+", "_", sanitized)
        # Remove leading/trailing underscores
        sanitized = sanitized.strip("_")
        return sanitized

    def __init__(self, title: str) -> None:
        """Initialize the diagram builder.

        Args:
            title: The title of the diagram.
        """
        self.title = title
        self.nodes: list[Node] = []
        self.links: list[Link] = []
        self.styles: dict[str, str] = {}

    def add_node(self, name: str, shape: str = "normal") -> Node:
        """Add a node to the diagram.

        Args:
            name: The name/label of the node.
            shape: The shape of the node. Options include:
                - "normal": Rectangle with square corners
                - "round-edge": Rectangle with rounded corners
                - "stadium-shape": Stadium-shaped (pill shape)
                - "subroutine-shape": Rectangle with extra lines
                - "cylindrical": Database cylinder
                - "circle": Circle
                - "label-shape": Asymmetric label shape
                - "rhombus": Diamond/decision shape
                - "hexagon": Hexagon
                - "parallelogram": Parallelogram
                - "parallelogram-alt": Alt parallelogram
                - "trapezoid": Trapezoid
                - "trapezoid-alt": Alt trapezoid
                - "double-circle": Double circle

        Returns:
            The created Node object.
        """
        node_id = self._sanitize_node_id(name)
        node = Node(id=node_id, content=name, shape=shape)
        self.nodes.append(node)
        return node

    def add_link(self, source: Node, target: Node, label: str = "") -> Link:
        """Add a link between two nodes.

        Args:
            source: The source node.
            target: The target node.
            label: Optional label text to display on the link (e.g., "Yes", "No").

        Returns:
            The created Link object.
        """
        link = Link(origin=source, end=target, message=label)
        self.links.append(link)
        return link

    def add_style(self, node: Node, fill_color: str) -> None:
        """Add a style for a node with a custom fill color.

        Args:
            node: The node to style.
            fill_color: The fill color in hex format (e.g., "#ffcccc" or "ffcccc").
        """
        # Normalize the color to include '#' if not present
        color = fill_color if fill_color.startswith("#") else f"#{fill_color}"
        self.styles[node.id] = color

    def build(self) -> MermaidDiagram:
        """Build and return the Mermaid diagram.

        Returns:
            A MermaidDiagram object containing all nodes and links.
        """
        return MermaidDiagram(title=self.title, nodes=self.nodes, links=self.links)

    def render(self) -> str:
        """Build and render the diagram as a string.

        Returns:
            The Mermaid diagram syntax as a string.
        """
        diagram = self.build()
        diagram_str = str(diagram)

        # Add style definitions if any exist
        if self.styles:
            style_lines = []
            for node_id, color in self.styles.items():
                style_lines.append(f"style {node_id} fill:{color}")
            diagram_str += "\n" + "\n".join(style_lines)

        return diagram_str

    def save_image(self, output_path: str | Path, format: str = "png", width: int = 2400) -> Path:
        """Save the diagram as an image file.

        Uses the mermaid.ink API to render the diagram to PNG or SVG.

        Args:
            output_path: Path where the image should be saved.
            format: Image format, either "png" or "svg". Defaults to "png".
            width: Width of the output image in pixels. Default is 2400 for high
                quality output suitable for documents. Use higher values (e.g., 3600)
                for even higher resolution.

        Returns:
            Path object pointing to the saved image file.

        Raises:
            ValueError: If format is not "png" or "svg".
        """
        if format not in ("png", "svg"):
            raise ValueError(f"Format must be 'png' or 'svg', got '{format}'")

        output_path = Path(output_path)
        mermaid_code = self.render()

        # Use mermaid-py to render the diagram with specified width
        mermaid = Mermaid(mermaid_code, width=width)

        if format == "png":
            mermaid.to_png(output_path)
        else:
            mermaid.to_svg(output_path)

        return output_path


def create_family_diagram() -> str:
    """Create a sample family tree diagram.

    This example is based on the Little Women family from the guide.

    Returns:
        The rendered Mermaid diagram as a string.
    """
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

    return builder.render()


def create_ai_sa_decision_flowchart() -> str:
    """Create an AI SA decision flowchart diagram.

    This flowchart helps determine when to engage the AI SA team.

    Returns:
        The rendered Mermaid diagram as a string.
    """
    builder = DiagramBuilder(title="AI SA Engagement Decision Flow")

    # Create nodes with appropriate shapes
    start = builder.add_node("AE/SA needs AI help", shape="stadium-shape")
    decision_maker = builder.add_node(
        "Decision maker or<br/>tech leader attending?", shape="rhombus"
    )

    account_sa = builder.add_node("Contact Account SA<br/>Not ready for AI SA", shape="normal")
    discovery = builder.add_node("Discovery done?", shape="rhombus")

    temporal_knowledge = builder.add_node("Customer has<br/>Temporal knowledge?", shape="rhombus")

    clear_outcome = builder.add_node("Clear outcome<br/>defined?", shape="rhombus")

    product_roadmap = builder.add_node("Need product<br/>roadmap info?", shape="rhombus")

    eng_pm = builder.add_node("Contact Temporal<br/>Engineering/PM", shape="normal")
    partnership = builder.add_node("About tech<br/>partnership?", shape="rhombus")

    partnership_team = builder.add_node("Contact Temporal<br/>Partnership Team", shape="normal")
    custom_work = builder.add_node("Need custom demo,<br/>deck, or deep dive?", shape="rhombus")

    submit_intake = builder.add_node("Submit AI SA Intake for Review", shape="normal")

    lead_time = builder.add_node("Enough lead time?<br/>5+ business days", shape="rhombus")

    get_lead_time = builder.add_node(
        "Get more lead time<br/>or use pre-made assets", shape="normal"
    )

    # Create links with labels
    builder.add_link(start, decision_maker)

    builder.add_link(decision_maker, account_sa, "No")
    builder.add_link(decision_maker, discovery, "Yes")

    builder.add_link(discovery, account_sa, "No")
    builder.add_link(discovery, temporal_knowledge, "Yes")

    builder.add_link(temporal_knowledge, account_sa, "No")
    builder.add_link(temporal_knowledge, clear_outcome, "Yes")

    builder.add_link(clear_outcome, account_sa, "No")
    builder.add_link(clear_outcome, product_roadmap, "Yes")

    builder.add_link(product_roadmap, eng_pm, "Yes")
    builder.add_link(product_roadmap, partnership, "No")

    builder.add_link(partnership, partnership_team, "Yes")
    builder.add_link(partnership, custom_work, "No")

    builder.add_link(custom_work, lead_time, "Yes")
    builder.add_link(custom_work, submit_intake, "No")

    builder.add_link(lead_time, submit_intake, "Yes")
    builder.add_link(lead_time, get_lead_time, "No")

    # Add styles
    builder.add_style(account_sa, "#ffcccc")
    builder.add_style(eng_pm, "#ffffcc")
    builder.add_style(partnership_team, "#ffffcc")
    builder.add_style(submit_intake, "#ccffcc")
    builder.add_style(get_lead_time, "#ffeecc")

    return builder.render()
