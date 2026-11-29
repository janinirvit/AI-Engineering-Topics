import os
import tempfile
from typing import Optional

import streamlit as st
from dotenv import load_dotenv
from youtube_video_summarizer import YoutubeVideoSummarizer

load_dotenv()

# Streamlit page configuration
st.set_page_config(
    page_title="YouTube Video Summarizer",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for professional styling
st.markdown(
    """
    <style>
    /* Main container styling */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .header-container h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: bold;
    }
    
    .header-container p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    /* Summary box styling */
    .summary-box {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    /* Transcript box styling */
    .transcript-box {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
        max-height: 400px;
        overflow-y: auto;
    }
    
    /* Model info styling */
    .model-info {
        background: #e8f4f8;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #17a2b8;
        margin: 1rem 0;
    }
    
    /* Success message */
    .success-message {
        background: #d4edda;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
        color: #155724;
    }
    
    /* Error message */
    .error-message {
        background: #f8d7da;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
        color: #721c24;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 5px;
        font-weight: bold;
        padding: 0.5rem 1.5rem;
        transition: transform 0.2s;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Initialize session state
if "summarizer" not in st.session_state:
    st.session_state.summarizer = None
if "current_result" not in st.session_state:
    st.session_state.current_result = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


def initialize_summarizer(llm_type: str, llm_model: str, embedding_type: str) -> bool:
    """Initialize the YouTube video summarizer with selected models."""
    try:
        st.session_state.summarizer = YoutubeVideoSummarizer(
            llm_type=llm_type,
            llm_model_name=llm_model,
            embedding_type=embedding_type,
        )
        return True
    except Exception as e:
        st.error(f"❌ Error initializing summarizer: {str(e)}")
        return False


def process_video(url: str) -> Optional[dict]:
    """Process a YouTube video and return the result."""
    if not st.session_state.summarizer:
        st.error("❌ Summarizer not initialized. Please configure models first.")
        return None

    try:
        progress_placeholder = st.empty()
        progress_bar = st.progress(0)

        with st.spinner("🔄 Processing video..."):
            progress_placeholder.info("📥 Downloading video and extracting audio...")
            progress_bar.progress(20)

            progress_placeholder.info("🎧 Transcribing audio...")
            progress_bar.progress(40)

            progress_placeholder.info("📄 Creating documents and chunking text...")
            progress_bar.progress(60)

            progress_placeholder.info("📊 Generating summary...")
            progress_bar.progress(80)

            result = st.session_state.summarizer.process_video(url)
            progress_bar.progress(100)
            progress_placeholder.empty()

        if result:
            st.session_state.current_result = result
            st.session_state.chat_history = []
            return result
        else:
            st.error("❌ Failed to process video. Please check the URL and try again.")
            return None

    except Exception as e:
        st.error(f"❌ Error processing video: {str(e)}")
        return None


def main():
    # Header
    st.markdown(
        """
        <div class="header-container">
            <h1>🎬 YouTube Video Summarizer</h1>
            <p>Transform YouTube videos into concise summaries and ask questions about the content</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        st.markdown("---")

        # LLM Model Selection
        st.subheader("🤖 Language Model")
        llm_type = st.radio("Select LLM Provider:", ["OpenAI", "Ollama"], key="llm_type_radio")
        llm_type_lower = llm_type.lower()

        if llm_type == "OpenAI":
            llm_model = st.selectbox(
                "Select Model:",
                ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo"],
                key="openai_model",
                help="Choose your preferred OpenAI model",
            )
        else:
            llm_model = st.text_input(
                "Ollama Model Name:",
                "llama3.2",
                help="Enter the Ollama model name (e.g., llama3.2, mistral)",
                key="ollama_model",
            )

        st.markdown("---")

        # Embedding Model Selection
        st.subheader("🔍 Embedding Model")
        embedding_type = st.radio(
            "Select Embedding Provider:",
            ["OpenAI", "Chroma/HuggingFace", "Nomic (via Ollama)"],
            key="embedding_radio",
            help="Choose the embedding model for document vectorization",
        )

        embedding_map = {
            "OpenAI": "openai",
            "Chroma/HuggingFace": "chroma",
            "Nomic (via Ollama)": "nomic",
        }
        embedding_type_lower = embedding_map[embedding_type]

        st.markdown("---")

        # Initialize button
        if st.button("✅ Initialize Summarizer", use_container_width=True):
            if initialize_summarizer(llm_type_lower, llm_model, embedding_type_lower):
                st.success("✅ Summarizer initialized successfully!")
                model_info = st.session_state.summarizer.get_model_info()
                st.markdown(
                    f"""
                    <div class="model-info">
                        <strong>Current Configuration:</strong><br>
                        <strong>LLM:</strong> {model_info['llm_type']} ({model_info['llm_model']})<br>
                        <strong>Embeddings:</strong> {model_info['embedding_type']}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # Main content area
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📺 Video Input")

        # YouTube URL input
        youtube_url = st.text_input(
            "Enter YouTube URL:",
            placeholder="https://www.youtube.com/watch?v=...",
            help="Paste a valid YouTube video URL",
        )

        # Process button
        col_button1, col_button2 = st.columns(2)
        with col_button1:
            if st.button("🚀 Process Video", use_container_width=True, type="primary"):
                if not st.session_state.summarizer:
                    st.error("❌ Please initialize the summarizer first using the sidebar configuration")
                elif not youtube_url:
                    st.error("❌ Please enter a valid YouTube URL")
                else:
                    process_video(youtube_url)

        with col_button2:
            if st.button("🔄 Clear Results", use_container_width=True):
                st.session_state.current_result = None
                st.session_state.chat_history = []
                st.rerun()

    with col2:
        if st.session_state.summarizer:
            model_info = st.session_state.summarizer.get_model_info()
            st.info(
                f"""
                **Current Model:**
                - LLM: {model_info['llm_model']}
                - Embedding: {model_info['embedding_type']}
                """
            )

    # Display results if available
    if st.session_state.current_result:
        st.markdown("---")

        result = st.session_state.current_result

        # Video info and summary section
        st.subheader("📹 Video Information")

        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(f"**Title:** {result['title']}")
        with col2:
            transcript_length = len(result["full_transcript"].split())
            st.info(f"**Transcript Length:** {transcript_length:,} words")

        # Summary section
        st.subheader("📋 Summary")
        with st.container():
            st.markdown(
                f'<div class="summary-box">{result["summary"]}</div>',
                unsafe_allow_html=True,
            )

        # Q&A Section
        st.subheader("💬 Ask Questions About the Video")

        question = st.text_input(
            "What would you like to know about this video?",
            placeholder="Ask a question about the video content...",
            key="qa_question",
        )

        if question:
            if st.button("🔍 Get Answer", use_container_width=True, type="primary"):
                try:
                    with st.spinner("⏳ Generating answer..."):
                        response = result["qa_chain"].invoke({"question": question})
                        answer = response.get("answer", "No answer generated")

                    # Add to chat history
                    st.session_state.chat_history.append({"question": question, "answer": answer})

                    # Display the answer
                    st.success("✅ Answer generated!")
                    st.markdown(f"**Q:** {question}")
                    st.markdown(f"**A:** {answer}")

                except Exception as e:
                    st.error(f"❌ Error generating answer: {str(e)}")

        # Chat history
        if st.session_state.chat_history:
            st.subheader("📚 Conversation History")
            for i, item in enumerate(st.session_state.chat_history):
                with st.expander(f"Q{i + 1}: {item['question'][:50]}..."):
                    st.markdown(f"**Question:** {item['question']}")
                    st.markdown(f"**Answer:** {item['answer']}")

        # Transcript section
        st.subheader("📄 Full Transcript")
        with st.expander("Click to view full transcript", expanded=False):
            st.markdown(
                f'<div class="transcript-box">{result["full_transcript"]}</div>',
                unsafe_allow_html=True,
            )

        # Export options
        st.subheader("💾 Export Results")
        col1, col2 = st.columns(2)

        with col1:
            if st.button("📥 Download Summary", use_container_width=True):
                summary_text = f"""
YouTube Video Summary
=====================

Title: {result['title']}

Summary:
--------
{result['summary']}

Transcript:
-----------
{result['full_transcript']}
"""
                st.download_button(
                    label="📄 Download Summary (TXT)",
                    data=summary_text,
                    file_name=f"summary_{result['title'][:30].replace(' ', '_')}.txt",
                    mime="text/plain",
                )

        with col2:
            if st.button("📋 Download Transcript", use_container_width=True):
                st.download_button(
                    label="📄 Download Transcript (TXT)",
                    data=result["full_transcript"],
                    file_name=f"transcript_{result['title'][:30].replace(' ', '_')}.txt",
                    mime="text/plain",
                )

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style="text-align: center; color: gray; font-size: 0.9rem;">
            <p>🎬 YouTube Video Summarizer | Powered by LangChain & OpenAI</p>
            <p>Requires FFmpeg, Whisper, and yt-dlp for video processing</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
