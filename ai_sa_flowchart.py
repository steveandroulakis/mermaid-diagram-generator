#!/usr/bin/env python3
"""Script to generate the AI SA decision flowchart."""

from mermaid_diagram_generator.diagram_builder import (
    DiagramBuilder,
    create_ai_sa_decision_flowchart,
)


def main() -> None:
    """Generate the AI SA decision flowchart."""
    # Generate using the helper function
    diagram_text = create_ai_sa_decision_flowchart()

    print("Mermaid Diagram Syntax:")
    print(diagram_text)
    print()

    # Now generate the image
    # We need to recreate the builder to save the image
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

    lead_time = builder.add_node("Enough lead time?<br/>See doc for SLA", shape="rhombus")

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

    # Save as PNG image with high resolution for Google Docs
    png_file = builder.save_image("ai_sa_flowchart.png", format="png", width=4800)
    print(f"PNG diagram saved to: {png_file}")

    # Save as SVG image
    svg_file = builder.save_image("ai_sa_flowchart.svg", format="svg")
    print(f"SVG diagram saved to: {svg_file}")


if __name__ == "__main__":
    main()
