import streamlit as st


def render_input_box() -> tuple[str, bool, bool]:
    """Render the text input area and controls. Returns (text, use_gpt, submitted)."""
    st.subheader("Submit Content for Moderation")
    text = st.text_area(
        "Enter text to analyze",
        height=180,
        placeholder="Paste or type content here...",
    )
    col1, col2 = st.columns([1, 1])
    with col1:
        use_gpt = st.checkbox("Include GPT analysis", value=True)
    with col2:
        submitted = st.button("Analyze", type="primary", use_container_width=True)
    return text, use_gpt, submitted