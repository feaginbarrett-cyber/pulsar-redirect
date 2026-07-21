import streamlit as st

st.set_page_config(
    page_title="Pulsar Stock Analysis Engine",
    page_icon="◈",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&display=swap');

* { margin: 0; padding: 0; box-sizing: border-box; }

html, body, [class*="css"], .stApp {
    font-family: 'IBM Plex Mono', monospace;
    background: #0A0A0A !important;
    color: #F0F0F0;
}
.main, .block-container {
    background: #0A0A0A !important;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 100vh;
    padding: 2rem !important;
}
#MainMenu, footer, header { visibility: hidden }
[data-testid="stDecoration"] { display: none }

.card {
    border: 1px solid #1E1E1E;
    padding: 3rem 3.5rem;
    max-width: 560px;
    margin: 0 auto;
    text-align: center;
    background: #111111;
}
.wordmark {
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.36em;
    text-transform: uppercase;
    color: #F0F0F0;
    border-left: 3px solid #F0F0F0;
    padding-left: 0.75rem;
    text-align: left;
    margin-bottom: 0.25rem;
}
.sub {
    font-size: 0.55rem;
    letter-spacing: 0.24em;
    text-transform: uppercase;
    color: #777777;
    padding-left: calc(0.75rem + 3px);
    text-align: left;
    margin-bottom: 2.5rem;
}
.divider {
    border: none;
    border-top: 1px solid #1E1E1E;
    margin: 2rem 0;
}
.message-label {
    font-size: 0.5rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: #555555;
    margin-bottom: 1rem;
}
.message {
    font-size: 0.78rem;
    color: #AAAAAA;
    line-height: 1.8;
    margin-bottom: 2rem;
    font-family: 'IBM Plex Mono', monospace;
}
.btn-link {
    display: inline-block;
    background: #F0F0F0;
    color: #000000;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    padding: 0.75rem 2.5rem;
    text-decoration: none;
    border: none;
    cursor: pointer;
    transition: opacity 0.15s;
}
.btn-link:hover { opacity: 0.85; }
.footnote {
    font-size: 0.48rem;
    color: #333333;
    letter-spacing: 0.1em;
    margin-top: 2rem;
    text-transform: uppercase;
}
</style>

<div class="card">
    <div class="wordmark">Pulsar</div>
    <div class="sub">AI-Powered Stock Analysis Engine</div>
    <hr class="divider">
    <div class="message-label">Project Update</div>
    <div class="message">
        This project has been migrated to Railway to support
        unrestricted data access, expanded research capabilities,
        and improved security and privacy.
    </div>
    <a href="https://pulsarequity.up.railway.app" target="_blank" class="btn-link">
        ◈ &nbsp; Open Project
    </a>
    <div class="footnote">Pulsar &nbsp;·&nbsp; For Educational and Research Purposes Only</div>
</div>
""", unsafe_allow_html=True)
