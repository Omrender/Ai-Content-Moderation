import streamlit as st
import plotly.graph_objects as go

SEVERITY_COLORS_MAP = {
    0: "#2ecc71",  # Safe - green
    2: "#f1c40f",  # Low - yellow
    4: "#e67e22",  # Medium - orange
    6: "#e74c3c",  # High - red
}


def render_severity_chart(safety_results: dict):
    """Render a bar chart of content safety severity scores."""
    categories = []
    severities = []
    colors = []
    for category, info in safety_results.items():
        categories.append(category.replace("_", " ").title())
        sev = info.get("severity", 0)
        severities.append(sev)
        colors.append(SEVERITY_COLORS_MAP.get(sev, "#95a5a6"))

    fig = go.Figure(
        data=[
            go.Bar(
                x=categories,
                y=severities,
                marker_color=colors,
                text=[info.get("label", "") for info in safety_results.values()],
                textposition="outside",
            )
        ]
    )
    fig.update_layout(
        title="Content Safety Severity by Category",
        yaxis=dict(title="Severity", range=[0, 7], dtick=2),
        xaxis=dict(title="Category"),
        height=350,
        margin=dict(t=50, b=50),
    )
    st.plotly_chart(fig, use_container_width=True)


def render_severity_radar(safety_results: dict):
    """Render a radar chart of content safety severity scores."""
    categories = [c.replace("_", " ").title() for c in safety_results.keys()]
    severities = [info.get("severity", 0) for info in safety_results.values()]
    # Close the radar polygon
    if categories:
        categories.append(categories[0])
        severities.append(severities[0])

    fig = go.Figure(
        data=[
            go.Scatterpolar(
                r=severities,
                theta=categories,
                fill="toself",
                marker_color="#e74c3c",
            )
        ]
    )
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 6])),
        title="Severity Radar",
        height=350,
        margin=dict(t=50, b=30),
    )
    st.plotly_chart(fig, use_container_width=True)