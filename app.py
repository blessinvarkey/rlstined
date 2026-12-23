"""Streamlit entry point for the mobile RLStined reader."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="RLStined · The Bhangarh House", page_icon="👻", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
.stApp {background:#14110f}
[data-testid="stHeader"], [data-testid="stToolbar"], footer {display:none!important}
[data-testid="stMainBlockContainer"], .block-container {padding:0!important;max-width:none!important}
[data-testid="stVerticalBlock"] {gap:0!important}
iframe[data-testid="stIFrame"], iframe[title="st.iframe"], iframe[title="streamlit.components.v1.html"] {display:block;width:100%!important;height:100dvh!important;border:0!important}
</style>""", unsafe_allow_html=True)
html = (ROOT / "index.html").read_text(encoding="utf-8")
data = (ROOT / "story-data.js").read_text(encoding="utf-8")
html = html.replace('<script src="story-data.js"></script>',
                    '<script>window.IMAGE_BASE="https://raw.githubusercontent.com/blessinvarkey/rlstined/main/";\n' +
                    data + '</script>')
components.html(html, height=800, scrolling=True)
