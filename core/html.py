"""Render raw HTML blocks safely inside Streamlit markdown."""

import streamlit as st


def html_block(markup: str) -> None:
    """Remove indentation and blank lines so markdown never shows the HTML as text."""
    lines = [line.strip() for line in markup.strip().splitlines() if line.strip()]
    st.markdown("\n".join(lines), unsafe_allow_html=True)
