import streamlit as st

ACTION_COLORS = {
    "allow": "green",
    "flag": "orange",
    "block": "red",
}

SEVERITY_COLORS = {
    "Safe": "🟢",
    "Low": "🟡",
    "Medium": "🟠",
    "High": "🔴",
}


def render_result_card(result: dict):
    """Render the moderation result card."""
    flagged = result.get("flagged", False)
    safety = result.get("content_safety", {})
    gpt = result.get("gpt_analysis")

    # Overall status
    if flagged:
        st.error("Content Flagged — potentially harmful content detected.")
    else:
        st.success("Content appears safe.")

    # Content Safety scores
    st.subheader("Content Safety Scores")
    cols = st.columns(len(safety) or 1)
    for col, (category, info) in zip(cols, safety.items()):
        icon = SEVERITY_COLORS.get(info.get("label"), "⚪")
        with col:
            st.metric(
                label=category.replace("_", " ").title(),
                value=f"{icon} {info.get('label', 'N/A')}",
                delta=f"Severity: {info.get('severity', 'N/A')}",
                delta_color="off",
            )

    # GPT Analysis
    if gpt and "error" not in gpt:
        st.subheader("GPT Analysis")
        action = gpt.get("suggested_action", "unknown")
        color = ACTION_COLORS.get(action, "gray")
        st.markdown(f"**Suggested Action:** :{color}[{action.upper()}]")
        st.markdown(f"**Summary:** {gpt.get('summary', 'N/A')}")
        st.markdown(f"**Explanation:** {gpt.get('explanation', 'N/A')}")
    elif gpt and "error" in gpt:
        st.warning(f"GPT analysis failed: {gpt['error']}")