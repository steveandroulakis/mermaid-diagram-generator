"""Tests for the DiagramBuilder class."""

from pathlib import Path

import pytest
from python_mermaid.diagram import Link, MermaidDiagram, Node

from mermaid_diagram_generator.diagram_builder import (
    DiagramBuilder,
    create_ai_sa_decision_flowchart,
    create_family_diagram,
)


class TestDiagramBuilder:
    """Test cases for the DiagramBuilder class."""

    def test_initialization(self) -> None:
        """Test that DiagramBuilder initializes correctly."""
        builder = DiagramBuilder(title="Test Diagram")
        assert builder.title == "Test Diagram"
        assert builder.nodes == []
        assert builder.links == []

    def test_add_node(self) -> None:
        """Test adding a node to the diagram."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("TestNode")

        assert isinstance(node, Node)
        assert len(builder.nodes) == 1
        assert builder.nodes[0] == node

    def test_add_multiple_nodes(self) -> None:
        """Test adding multiple nodes to the diagram."""
        builder = DiagramBuilder(title="Test")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        node3 = builder.add_node("Node3")

        assert len(builder.nodes) == 3
        assert builder.nodes == [node1, node2, node3]

    def test_add_link(self) -> None:
        """Test adding a link between nodes."""
        builder = DiagramBuilder(title="Test")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        link = builder.add_link(node1, node2)

        assert isinstance(link, Link)
        assert len(builder.links) == 1
        assert builder.links[0] == link

    def test_add_multiple_links(self) -> None:
        """Test adding multiple links between nodes."""
        builder = DiagramBuilder(title="Test")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        node3 = builder.add_node("Node3")

        link1 = builder.add_link(node1, node2)
        link2 = builder.add_link(node2, node3)
        link3 = builder.add_link(node1, node3)

        assert len(builder.links) == 3
        assert builder.links == [link1, link2, link3]

    def test_build(self) -> None:
        """Test building a diagram."""
        builder = DiagramBuilder(title="Test Diagram")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        builder.add_link(node1, node2)

        diagram = builder.build()

        assert isinstance(diagram, MermaidDiagram)

    def test_render(self) -> None:
        """Test rendering a diagram to string."""
        builder = DiagramBuilder(title="Test Diagram")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        builder.add_link(node1, node2)

        result = builder.render()

        assert isinstance(result, str)
        assert "Test Diagram" in result
        assert "graph TD" in result
        assert "Node1" in result
        assert "Node2" in result
        assert "--->" in result

    def test_empty_diagram(self) -> None:
        """Test creating an empty diagram with no nodes or links."""
        builder = DiagramBuilder(title="Empty")
        result = builder.render()

        assert isinstance(result, str)
        assert "Empty" in result
        assert "graph TD" in result

    def test_save_image_png(self, tmp_path: Path) -> None:
        """Test saving diagram as PNG image."""
        builder = DiagramBuilder(title="Test Image")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        builder.add_link(node1, node2)

        output_file = tmp_path / "test_diagram.png"
        result = builder.save_image(output_file, format="png")

        assert result == output_file
        assert output_file.exists()
        assert output_file.suffix == ".png"
        assert output_file.stat().st_size > 0

    def test_save_image_svg(self, tmp_path: Path) -> None:
        """Test saving diagram as SVG image."""
        builder = DiagramBuilder(title="Test SVG")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        builder.add_link(node1, node2)

        output_file = tmp_path / "test_diagram.svg"
        result = builder.save_image(output_file, format="svg")

        assert result == output_file
        assert output_file.exists()
        assert output_file.suffix == ".svg"
        assert output_file.stat().st_size > 0

    def test_save_image_invalid_format(self, tmp_path: Path) -> None:
        """Test that invalid format raises ValueError."""
        builder = DiagramBuilder(title="Test")
        builder.add_node("Node1")

        output_file = tmp_path / "test.jpg"
        with pytest.raises(ValueError, match="Format must be 'png' or 'svg'"):
            builder.save_image(output_file, format="jpg")

    def test_save_image_with_string_path(self, tmp_path: Path) -> None:
        """Test saving image with string path instead of Path object."""
        builder = DiagramBuilder(title="Test String Path")
        builder.add_node("Node1")

        output_file = str(tmp_path / "test_string.png")
        result = builder.save_image(output_file)

        assert isinstance(result, Path)
        assert result.exists()
        assert result.suffix == ".png"


class TestCreateFamilyDiagram:
    """Test cases for the create_family_diagram function."""

    def test_create_family_diagram_returns_string(self) -> None:
        """Test that create_family_diagram returns a string."""
        result = create_family_diagram()
        assert isinstance(result, str)

    def test_create_family_diagram_content(self) -> None:
        """Test that create_family_diagram contains expected content."""
        result = create_family_diagram()

        assert "Little Women" in result
        assert "graph TD" in result
        assert "Meg" in result
        assert "Jo" in result
        assert "Beth" in result
        assert "Amy" in result
        assert "Robert March" in result

    def test_create_family_diagram_has_links(self) -> None:
        """Test that create_family_diagram includes relationship links."""
        result = create_family_diagram()

        # Should have arrow notation for links
        assert "--->" in result
        # Should have multiple links (at least 4 from Robert to each child)
        assert result.count("--->") >= 4


class TestDiagramBuilderNodeShapes:
    """Test cases for node shape functionality."""

    def test_add_node_with_rhombus_shape(self) -> None:
        """Test adding a node with rhombus (diamond) shape."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Decision", shape="rhombus")

        assert isinstance(node, Node)
        result = builder.render()
        assert "Decision" in result

    def test_add_node_with_stadium_shape(self) -> None:
        """Test adding a node with stadium shape."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Start", shape="stadium-shape")

        assert isinstance(node, Node)
        result = builder.render()
        assert "Start" in result

    def test_add_node_with_round_edge_shape(self) -> None:
        """Test adding a node with round edge shape."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Process", shape="round-edge")

        assert isinstance(node, Node)
        result = builder.render()
        assert "Process" in result


class TestDiagramBuilderLinkLabels:
    """Test cases for link label functionality."""

    def test_add_link_with_label(self) -> None:
        """Test adding a link with a label."""
        builder = DiagramBuilder(title="Test")
        node1 = builder.add_node("Start")
        node2 = builder.add_node("End")
        link = builder.add_link(node1, node2, "Yes")

        assert isinstance(link, Link)
        result = builder.render()
        assert "|Yes|" in result

    def test_add_link_without_label(self) -> None:
        """Test adding a link without a label."""
        builder = DiagramBuilder(title="Test")
        node1 = builder.add_node("Start")
        node2 = builder.add_node("End")
        link = builder.add_link(node1, node2)

        assert isinstance(link, Link)
        result = builder.render()
        assert "--->" in result


class TestDiagramBuilderStyling:
    """Test cases for node styling functionality."""

    def test_add_style_with_hash(self) -> None:
        """Test adding a style with # prefix."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Styled Node")
        builder.add_style(node, "#ff0000")

        result = builder.render()
        assert "style" in result
        assert "fill:#ff0000" in result

    def test_add_style_without_hash(self) -> None:
        """Test adding a style without # prefix."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Styled Node")
        builder.add_style(node, "ff0000")

        result = builder.render()
        assert "style" in result
        assert "fill:#ff0000" in result

    def test_multiple_styles(self) -> None:
        """Test adding multiple styles to different nodes."""
        builder = DiagramBuilder(title="Test")
        node1 = builder.add_node("Node1")
        node2 = builder.add_node("Node2")
        builder.add_style(node1, "#ff0000")
        builder.add_style(node2, "#00ff00")

        result = builder.render()
        assert "fill:#ff0000" in result
        assert "fill:#00ff00" in result

    def test_render_without_styles(self) -> None:
        """Test rendering a diagram without any styles."""
        builder = DiagramBuilder(title="Test")
        builder.add_node("Node")

        result = builder.render()
        assert "style" not in result


class TestNodeIdSanitization:
    """Test cases for node ID sanitization."""

    def test_sanitize_removes_special_characters(self) -> None:
        """Test that special characters are removed from node IDs."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Node with / and ? and ,")

        assert node.id == "node_with_and_and"

    def test_sanitize_handles_br_tags(self) -> None:
        """Test that <br/> tags are handled correctly."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Line1<br/>Line2")

        assert node.id == "line1_line2"

    def test_sanitize_removes_plus_signs(self) -> None:
        """Test that plus signs are removed."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("5+ items")

        assert node.id == "5_items"

    def test_sanitize_multiple_underscores(self) -> None:
        """Test that multiple consecutive underscores are collapsed."""
        builder = DiagramBuilder(title="Test")
        node = builder.add_node("Word   with   spaces")

        assert node.id == "word_with_spaces"


class TestCreateAiSaDecisionFlowchart:
    """Test cases for the create_ai_sa_decision_flowchart function."""

    def test_create_ai_sa_flowchart_returns_string(self) -> None:
        """Test that create_ai_sa_decision_flowchart returns a string."""
        result = create_ai_sa_decision_flowchart()
        assert isinstance(result, str)

    def test_create_ai_sa_flowchart_has_title(self) -> None:
        """Test that the flowchart has the correct title."""
        result = create_ai_sa_decision_flowchart()
        assert "AI SA Engagement Decision Flow" in result

    def test_create_ai_sa_flowchart_has_decision_nodes(self) -> None:
        """Test that the flowchart contains decision nodes."""
        result = create_ai_sa_decision_flowchart()
        assert "Decision maker" in result
        assert "Discovery done" in result
        assert "Temporal knowledge" in result

    def test_create_ai_sa_flowchart_has_link_labels(self) -> None:
        """Test that the flowchart has Yes/No labels on links."""
        result = create_ai_sa_decision_flowchart()
        assert "|Yes|" in result
        assert "|No|" in result

    def test_create_ai_sa_flowchart_has_styles(self) -> None:
        """Test that the flowchart includes style definitions."""
        result = create_ai_sa_decision_flowchart()
        assert "style" in result
        assert "fill:#ffcccc" in result
        assert "fill:#ffffcc" in result
        assert "fill:#ccffcc" in result
        assert "fill:#ffeecc" in result
