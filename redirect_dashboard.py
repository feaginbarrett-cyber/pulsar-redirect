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
    max-width: 580px;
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
.divider { border: none; border-top: 1px solid #1E1E1E; margin: 2rem 0; }
.status-label {
    font-size: 0.5rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: #C9A800;
    margin-bottom: 1rem;
}
.status-dot {
    display: inline-block;
    width: 6px;
    height: 6px;
    background: #C9A800;
    border-radius: 50%;
    margin-right: 0.5rem;
    vertical-align: middle;
}
.message {
    font-size: 0.78rem;
    color: #AAAAAA;
    line-height: 1.9;
    margin-bottom: 2rem;
    font-family: 'IBM Plex Mono', monospace;
}
.eta-box {
    border: 1px solid #1E1E1E;
    padding: 1rem 1.5rem;
    margin: 1.5rem 0;
    background: #0A0A0A;
}
.eta-label {
    font-size: 0.48rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #555555;
    margin-bottom: 0.4rem;
}
.eta-value {
    font-size: 0.9rem;
    font-weight: 600;
    color: #F0F0F0;
    letter-spacing: 0.06em;
}
.feature-list {
    text-align: left;
    margin: 1.5rem 0;
    border-top: 1px solid #1E1E1E;
    padding-top: 1.5rem;
}
.feature-label {
    font-size: 0.48rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #555555;
    margin-bottom: 0.8rem;
}
.feature-item {
    font-size: 0.65rem;
    color: #777777;
    line-height: 1.8;
    padding: 0.2rem 0;
    border-bottom: 1px solid #161616;
}
.feature-item::before {
    content: "→ ";
    color: #333333;
}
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
    <div class="status-label"><span class="status-dot"></span>Scheduled Maintenance</div>
    <div class="message">
        Pulsar is temporarily offline while we migrate to a new
        infrastructure platform. This upgrade expands the engine's
        research capabilities and data access well beyond what
        was previously possible.
    </div>
    <div class="eta-box">
        <div class="eta-label">Estimated Return</div>
        <div class="eta-value">July 20, 2026 &nbsp;·&nbsp; 8:00 AM ET</div>
    </div>
    <div class="feature-list">
        <div class="feature-label">What's changing</div>
        <div class="feature-item">Unrestricted financial data access across all market endpoints</div>
        <div class="feature-item">Expanded quantitative research pipeline</div>
        <div class="feature-item">Improved infrastructure security and data privacy</div>
        <div class="feature-item">Enhanced performance and reliability</div>
    </div>
    <div class="footnote">Pulsar &nbsp;·&nbsp; For Educational and Research Purposes Only</div>
</div>
""", unsafe_allow_html=True)
