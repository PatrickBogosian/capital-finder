"""World Capital Finder, coding by Patrick. Run it with: streamlit run app.py"""

import base64
import re
from pathlib import Path

import streamlit as st

HERE = Path(__file__).parent

st.set_page_config(
    page_title="World Capital Finder coding by Patrick",
    page_icon="🌍",
    layout="wide",
)


@st.cache_data
def build_page(version: tuple) -> str:
    """Return index.html with each {{file name}} replaced by that file's contents.

    The page is built once and kept until version changes.
    """

    def contents(match: re.Match) -> str:
        path = HERE / match[1]
        if path.suffix == ".webp":
            return base64.b64encode(path.read_bytes()).decode()
        return path.read_text(encoding="utf-8")

    html = (HERE / "index.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{([\w.-]+)\}\}", contents, html)


# When a file is edited, its time changes, and the page is built again.
version = tuple(sorted((p.name, p.stat().st_mtime_ns) for p in HERE.iterdir() if p.is_file()))

# Let the app fill the whole browser window instead of Streamlit's narrow column.
st.html(
    """<style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
    [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] { gap: 0; }
    [data-testid="stMain"] { overflow: hidden; }
    [data-testid="stElementContainer"]:has([data-testid="stIFrame"]) { height: 100vh; height: 100dvh; }
    [data-testid="stIFrame"] { display: block; border: 0; height: 100vh; height: 100dvh; }
    </style>"""
)

st.iframe(build_page(version), height=900, alt="World Capital Finder")
