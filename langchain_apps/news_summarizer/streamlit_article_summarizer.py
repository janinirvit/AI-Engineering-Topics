import os
import sys
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from news_summarizer import NewsArticleSummarizer
from streamlit_theme import apply_theme

load_dotenv()

# Streamlit page configuration
st.set_page_config(page_title="Article Summarizer", page_icon="📰", layout="wide", initial_sidebar_state="expanded")

# Apply unified dark theme
apply_theme()

# Main header
st.markdown('<div class="main-header">📰 Article Summarizer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-header">Extract key insights from any article using AI-powered summarization</div>',
    unsafe_allow_html=True,
)

# Sidebar configuration
with st.sidebar:
    st.markdown('<div class="sidebar-title">⚙️ Configuration</div>', unsafe_allow_html=True)
    st.divider()

    # Model selection
    model_name = st.selectbox(
        "🤖 Select Model:",
        ["gpt-4o-mini", "gpt-4", "gpt-3.5-turbo"],
        index=0,
        help="Choose the OpenAI model for summarization",
    )

    # Chain type selection - NEW!
    chain_type = st.selectbox(
        "⛓️ Select Chain Type:",
        ["stuff", "map_reduce", "refine"],
        index=1,
        help="""Choose the summarization chain type:
        • STUFF: Fast, best for small documents (<4k tokens)
        • MAP-REDUCE: Balanced speed/quality, handles large docs
        • REFINE: Highest quality, slower processing""",
    )

    # Summary type selection
    summary_type = st.radio(
        "📝 Summary Type:", ["detailed", "concise"], help="Choose between detailed or concise summary"
    )

    st.divider()
    st.markdown("### 💡 How to Use")
    st.markdown("""
    1. **Paste Article URL** - Any publicly accessible article
    2. **Select Model** - Choose processing speed vs quality
    3. **Select Chain Type** - Different algorithms for different needs
    4. **Choose Summary Type** - Detailed or concise
    5. **Click Summarize** - Wait for AI to process
    6. **Review & Download** - Save your summary
    """)

    st.divider()
    st.markdown("### 📌 About This Tool")
    st.markdown("""
    **Powered by:**
    - LangChain - Document orchestration
    - OpenAI GPT - Advanced language model
    - Streamlit - Beautiful UI

    **Supports:**
    - News articles
    - Blog posts
    - Research papers
    - Technical articles
    """)

st.divider()

# Input section with better styling
st.markdown('<div class="input-section">', unsafe_allow_html=True)

col1, col2 = st.columns([5, 1])

with col1:
    article_url = st.text_input(
        "📎 Enter Article URL:",
        placeholder="Paste the full URL of the article you want to summarize...",
        help="Example: https://example.com/article-title",
    )

with col2:
    summarize_button = st.button("🚀 Summarize", use_container_width=True, type="primary")

st.markdown("</div>", unsafe_allow_html=True)

# Processing section
if summarize_button:
    if not article_url:
        st.markdown('<div class="error-msg">❌ Please enter a valid article URL</div>', unsafe_allow_html=True)
    elif not article_url.startswith(("http://", "https://")):
        st.markdown(
            '<div class="error-msg">❌ Please enter a URL starting with http:// or https://</div>',
            unsafe_allow_html=True,
        )
    else:
        try:
            with st.spinner("🔄 Fetching and processing article... This may take a moment."):
                # Initialize summarizer with selected chain type
                summarizer = NewsArticleSummarizer(
                    api_key=os.getenv("OPENAI_API_KEY"),
                    model_type="openai",
                    model_name=model_name,
                    chain_type=chain_type,
                )

                # Summarize article
                result = summarizer.summarize_article(article_url, summary_type=summary_type)

                if "error" in result:
                    st.markdown(f'<div class="error-msg">❌ Error: {result["error"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(
                        '<div class="success-msg">✅ Article summarized successfully!</div>', unsafe_allow_html=True
                    )

                    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

                    # Display metadata in grid layout
                    st.markdown("### 📋 Article Information")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        st.markdown('<p class="info-label">📑 Title</p>', unsafe_allow_html=True)
                        st.markdown(f'<p class="info-value">{result["title"]}</p>', unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    with col2:
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        st.markdown('<p class="info-label">📅 Published Date</p>', unsafe_allow_html=True)
                        if result["publish_date"]:
                            st.markdown(
                                f'<p class="info-value">{str(result["publish_date"])}</p>', unsafe_allow_html=True
                            )
                        else:
                            st.markdown('<p class="info-value">Date not available</p>', unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        st.markdown(
                            '<p class="info-label">🤖 Model Used</p>',
                            unsafe_allow_html=True,
                        )
                        model_type = result["model_info"]["type"].upper()
                        model_name = result["model_info"]["name"]
                        st.markdown(
                            f'<p class="info-value">{model_type} - {model_name}</p>',
                            unsafe_allow_html=True,
                        )
                        st.markdown("</div>", unsafe_allow_html=True)

                    with col2:
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        st.markdown('<p class="info-label">⛓️ Chain Type</p>', unsafe_allow_html=True)
                        chain_display = result["chain_type"].upper().replace("_", "-")
                        st.markdown(f'<p class="info-value">{chain_display}</p>', unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    with col3:
                        st.markdown('<div class="result-card">', unsafe_allow_html=True)
                        st.markdown('<p class="info-label">✍️ Authors</p>', unsafe_allow_html=True)
                        if result["authors"]:
                            st.markdown(
                                f'<p class="info-value">{", ".join(result["authors"])}</p>', unsafe_allow_html=True
                            )
                        else:
                            st.markdown('<p class="info-value">Authors not available</p>', unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

                    # Summary section
                    st.markdown("### 📝 AI-Generated Summary")
                    st.markdown('<div class="summary-section">', unsafe_allow_html=True)

                    # Extract summary text
                    summary_text = result["summary"].get("output_text", str(result["summary"]))
                    st.markdown(f'<div class="summary-content">{summary_text}</div>', unsafe_allow_html=True)

                    st.markdown("</div>", unsafe_allow_html=True)

                    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

                    # Document content sections
                    st.markdown("### 📄 Original Document Chunks")

                    # Get input documents
                    input_docs = result["summary"].get("input_documents", [])

                    if len(input_docs) > 0:
                        with st.expander("📄 First Document Chunk", expanded=False):
                            st.markdown('<div class="doc-content">', unsafe_allow_html=True)
                            st.write(input_docs[0].page_content)
                            st.markdown("</div>", unsafe_allow_html=True)

                    if len(input_docs) > 1:
                        with st.expander("📄 Second Document Chunk", expanded=False):
                            st.markdown('<div class="doc-content">', unsafe_allow_html=True)
                            st.write(input_docs[1].page_content)
                            st.markdown("</div>", unsafe_allow_html=True)

                    if len(input_docs) > 2:
                        with st.expander(f"📄 Additional Chunks ({len(input_docs) - 2} more)", expanded=False):
                            for idx, doc in enumerate(input_docs[2:], start=3):
                                with st.expander(f"Chunk {idx}", expanded=False):
                                    st.markdown('<div class="doc-content">', unsafe_allow_html=True)
                                    st.write(doc.page_content)
                                    st.markdown("</div>", unsafe_allow_html=True)

                    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

                    # Download and sharing options
                    st.markdown("### 📥 Export & Share")

                    col1, col2, col3 = st.columns(3)

                    # Create formatted summary text for download
                    export_text = f"""╔═══════════════════════════════════════════════════════════╗
║           ARTICLE SUMMARY REPORT                           ║
╚═══════════════════════════════════════════════════════════╝

📑 TITLE
{result["title"]}

📅 PUBLICATION DATE
{result["publish_date"] if result["publish_date"] else "Not available"}

✍️ AUTHORS
{", ".join(result["authors"]) if result["authors"] else "Not available"}

🤖 AI MODEL USED
{result["model_info"]["type"].upper()} - {result["model_info"]["name"]}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 SUMMARY
{summary_text}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔗 SOURCE URL
{article_url}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Generated using Article Summarizer with LangChain & OpenAI
{pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")}
"""

                    with col1:
                        st.download_button(
                            label="📄 Download Summary",
                            data=export_text,
                            file_name="article_summary.txt",
                            mime="text/plain",
                        )

                    with col2:
                        st.info("💡 Tip: Copy the summary and share on LinkedIn, email, or documents")

        except Exception as e:
            st.markdown(f'<div class="error-msg">❌ An error occurred: {str(e)}</div>', unsafe_allow_html=True)
            st.info("💡 Tip: Make sure your OpenAI API key is set correctly in the .env file")

# Footer
st.markdown(
    """
<div class="footer">
    <p>🚀 Built with Streamlit | Powered by LangChain & OpenAI</p>
    <p>Save time, extract insights, stay informed.</p>
</div>
""",
    unsafe_allow_html=True,
)
