import os
import sys
import tempfile
from pathlib import Path
from typing import List

import sounddevice as sd
import soundfile as sf
import streamlit as st
import whisper
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from langchain_classic.chains.conversational_retrieval.base import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_community.document_loaders import (
    DirectoryLoader,
    PyPDFLoader,
    TextLoader,
    UnstructuredMarkdownLoader,
)
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from streamlit_theme import apply_theme

load_dotenv()

# Streamlit page configuration
st.set_page_config(page_title="Voice RAG Assistant", layout="wide", initial_sidebar_state="expanded")

# Apply unified dark theme
apply_theme()


class DocumentProcessor:
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, chunk_overlap=200, separators=["\n\n", "\n", ". ", " ", ""]
        )
        self.embeddings = OpenAIEmbeddings()

    def load_documents(self, directory: str) -> List[Document]:
        """Load documents from different file types"""
        loader = {
            ".pdf": DirectoryLoader(directory, glob="**/*.pdf", loader_cls=PyPDFLoader),
            ".txt": DirectoryLoader(directory, glob="**/*.txt", loader_cls=TextLoader),
            ".md": DirectoryLoader(directory, glob="**/*.md", loader_cls=UnstructuredMarkdownLoader),
        }

        documents = []
        for file_type, loader in loader.items():
            try:
                loaded_docs = loader.load()
                documents.extend(loaded_docs)
                print(f"Loaded {len(loaded_docs)} documents from {file_type}")
            except Exception as e:
                print(f"Failed to load documents from {file_type}: {e}")

        return documents

    def process_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into smaller chunks"""
        split_docs = self.text_splitter.split_documents(documents)
        return split_docs

    def create_vector_store(self, documents: List[Document], persist_directory: str) -> Chroma:
        """Create a Chroma vectorstore from documents"""

        if os.path.exists(persist_directory) and os.listdir(persist_directory):
            print(f"Loading existing vectorstore from {persist_directory}")
            vectorstore = Chroma(persist_directory=persist_directory, embedding_function=self.embeddings)

        else:
            print(f"Creating new vectorstore at {persist_directory}")
            os.makedirs(persist_directory, exist_ok=True)

            vectorstore = Chroma.from_documents(
                documents=documents, embedding=self.embeddings, persist_directory=persist_directory
            )

        return vectorstore


class VoiceGenerator:
    def __init__(self, api_key: str):
        self.client = ElevenLabs(api_key=api_key)

        # Mapping of voice display names to actual ElevenLabs voice IDs
        # Note: These are the voices available with standard API access
        self.voice_id_map = {
            "Roger": "CwhRBWXzGAHq8TQ4Fs17",  # Laid-Back, Casual, Resonant
            "Sarah": "EXAVITQu4vr4xnSDxMaL",  # Mature, Reassuring, Confident
            "Laura": "FGY2WhTYpPnrIDTdsKH5",  # Enthusiast, Quirky Attitude
            "Charlie": "IKne3meq5aSn9XLyUdCD",  # Deep, Confident, Energetic
            "George": "JBFqnCBsd6RMkjVDRZzb",  # Warm, Captivating Storyteller
        }

        self.available_voices = list(self.voice_id_map.keys())
        self.default_voice = "Roger"

    def verify_voices(self):
        """Verify that the voice IDs are correct and available"""
        try:
            print("Verifying available voices from ElevenLabs API...")
            voices = self.client.voices.get_all()
            print(f"Found {len(voices.voices)} voices on ElevenLabs")

            for voice in voices.voices:
                print(f"  - {voice.name}: {voice.voice_id}")

            # Check if our mapped voices exist
            available_ids = {v.voice_id for v in voices.voices}
            for voice_name, voice_id in self.voice_id_map.items():
                if voice_id in available_ids:
                    print(f"[OK] {voice_name} ({voice_id}) is available")
                else:
                    print(f"[WARNING] {voice_name} ({voice_id}) NOT FOUND in your ElevenLabs account")

            return voices.voices
        except Exception as e:
            error_msg = str(e)
            if "missing_permissions" in error_msg or "unauthorized" in error_msg:
                print("[ERROR] Your ElevenLabs API key is missing required permissions!")
                print("[ERROR] Please go to https://elevenlabs.io/app/settings/api-keys")
                print("[ERROR] And ensure your key has: 'text_to_speech' and 'voices_read' permissions")
            else:
                print(f"[ERROR] verifying voices: {e}")
            return None

    def generate_voice_response(self, text: str, voice_name: str = None) -> str:
        """Generate voice from text"""
        try:
            # Use provided voice name or default
            selected_voice_name = voice_name if voice_name in self.available_voices else self.default_voice

            # Get the actual voice ID from the mapping
            voice_id = self.voice_id_map[selected_voice_name]

            print(f"DEBUG: Generating voice for '{selected_voice_name}' with voice_id: {voice_id}")
            print(f"DEBUG: Text length: {len(text)} characters")
            print(f"DEBUG: Using model: eleven_multilingual_v2")

            # Generate audio using the client with correct voice_id
            audio_generator = self.client.text_to_speech.convert(
                text=text, voice_id=voice_id, model_id="eleven_multilingual_v2"
            )
            audio_bytes = b"".join(audio_generator)

            print(f"DEBUG: Successfully generated audio ({len(audio_bytes)} bytes)")

            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
                temp_file.write(audio_bytes)
                print(f"DEBUG: Saved audio to {temp_file.name}")
            return temp_file.name
        except Exception as e:
            error_msg = str(e)
            print(f"ERROR generating voice: {type(e).__name__}")
            print(f"ERROR details: {error_msg}")

            # Provide helpful error messages
            if "missing_permissions" in error_msg or "unauthorized" in error_msg:
                print("[HELP] Your ElevenLabs API key is missing required permissions!")
                print("[HELP] Go to: https://elevenlabs.io/app/settings/api-keys")
                print("[HELP] Ensure your key has these permissions:")
                print("[HELP]   - text_to_speech")
                print("[HELP]   - voices_read (optional but helpful for debugging)")
            elif "voice_id" in error_msg.lower() or "not found" in error_msg.lower():
                print("[HELP] The voice ID might not exist in your account")
                print("[HELP] Try getting all available voices first with verify_voices()")
            elif "rate" in error_msg.lower():
                print("[HELP] You may have hit the rate limit. Wait a moment and try again.")

            import traceback

            traceback.print_exc()
            return None


class VoiceAssistantRAG:
    def __init__(self, eleven_api_key: str):
        self.whisper_model = whisper.load_model("base")
        self.llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = None
        self.qa_chain = None
        self.sample_rate = 44100
        self.voice_generator = VoiceGenerator(api_key=eleven_api_key)

    def setup_vector_store(self, vector_store):
        self.vector_store = vector_store

        memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm, retriever=self.vector_store.as_retriever(), memory=memory, verbose=True
        )

    def record_audio(self, duration: int = 5):
        """Record audio from the microphone"""
        try:
            print(f"Recording for {duration} seconds...")
            recording = sd.rec(int(duration * self.sample_rate), samplerate=self.sample_rate, channels=1, dtype="int16")
            sd.wait()
            return recording
        except Exception as e:
            print(f"Error recording audio: {e}")
            return None

    def transcribe_audio(self, audio_arr: any):
        """Transcribe audio using Whisper"""
        try:
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
            temp_file.close()
            sf.write(temp_file.name, audio_arr, self.sample_rate)
            result = self.whisper_model.transcribe(temp_file.name)
            os.unlink(temp_file.name)
            return result["text"]
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            return None

    def generate_response(self, query: str):
        """Generate a response using the QA chain"""
        try:
            if self.qa_chain is None:
                print("QA chain is not set up.")
                return None
            response = self.qa_chain.invoke({"question": query})
            return response["answer"] if "answer" in response else None
        except Exception as e:
            print(f"Error generating response: {e}")
            return None

    def text_to_speech(self, text: str, voice: str = None) -> str:
        """Convert text to speech using the voice generator"""
        try:
            audio_path = self.voice_generator.generate_voice_response(text=text, voice_name=voice)
            return audio_path
        except Exception as e:
            print(f"Error generating speech: {e}")
            return None


def setup_knowledge_base():
    st.title("Knowledge Base Setup")

    doc_processor = DocumentProcessor()

    uploaded_files = st.file_uploader("Upload your documents", accept_multiple_files=True, type=["pdf", "txt", "md"])

    if uploaded_files and st.button("Process Documents"):
        with st.spinner("Processing documents..."):
            temp_dir = tempfile.mkdtemp()

            # Save uploaded files
            for file in uploaded_files:
                file_path = os.path.join(temp_dir, file.name)
                with open(file_path, "wb") as f:
                    f.write(file.getbuffer())

            try:
                # Process documents
                documents = doc_processor.load_documents(temp_dir)
                processed_docs = doc_processor.process_documents(documents)

                # Create vector store
                vector_store = doc_processor.create_vector_store(processed_docs, "knowledge_base")

                # Store in session state
                st.session_state.vector_store = vector_store

                st.success(f"Processed {len(processed_docs)} document chunks!")

            except Exception as e:
                st.error(f"Error processing documents: {str(e)}")
            finally:
                # Cleanup
                for file in os.listdir(temp_dir):
                    os.remove(os.path.join(temp_dir, file))
                os.rmdir(temp_dir)


def main():
    # Check for API keys
    elevenlabs_api_key = os.getenv("ELEVEN_LABS_API_KEY")
    openai_api_key = os.getenv("OPENAI_API_KEY")

    if not all([elevenlabs_api_key, openai_api_key]):
        st.error("Please set ELEVEN_LABS_API_KEY and OPENAI_API_KEY in your environment variables")
        return

    # Navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ["Setup Knowledge Base", "Voice Assistant"])

    if page == "Setup Knowledge Base":
        vector_store = setup_knowledge_base()
        if vector_store:
            st.session_state.vector_store = vector_store

    else:  # Voice Assistant page
        if "vector_store" not in st.session_state:
            st.error("Please setup knowledge base first!")
            return

        st.title("Voice Assistant RAG System")

        # Initialize assistant
        assistant = VoiceAssistantRAG(elevenlabs_api_key)
        # Initialize the vector store and QA chain
        assistant.setup_vector_store(st.session_state.vector_store)

        # Voice selection
        try:
            available_voices = assistant.voice_generator.available_voices
            if available_voices:
                selected_voice = st.sidebar.selectbox(
                    "Select Voice",
                    available_voices,
                    index=(available_voices.index("Rachel") if "Rachel" in available_voices else 0),
                )
            else:
                st.warning("No voices available. Using default voice.")
                selected_voice = "Rachel"
        except Exception as e:
            st.error(f"Error loading voices: {e}")
            selected_voice = "Rachel"

        # Recording duration
        duration = st.sidebar.slider("Recording Duration (seconds)", 1, 10, 5)

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Start Recording"):
                with st.spinner(f"Recording for {duration} seconds..."):
                    audio_data = assistant.record_audio(duration)
                    st.session_state.audio_data = audio_data
                    st.success("Recording completed!")

        with col2:
            if st.button("Process Recording"):
                if "audio_data" not in st.session_state:
                    st.error("Please record audio first!")
                    return

                # Process recording
                with st.spinner("Transcribing..."):
                    query = assistant.transcribe_audio(st.session_state.audio_data)
                    if not query:
                        st.error("Failed to transcribe audio. Please try again.")
                        return
                    st.write("You said:", query)

                with st.spinner("Generating response..."):
                    try:
                        response = assistant.generate_response(query)
                        if not response:
                            st.error("Failed to generate response. Please try again.")
                            return
                        st.write("Response:", response)
                        st.session_state.last_response = response
                    except Exception as e:
                        st.error(f"Error generating response: {str(e)}")
                        return

                with st.spinner("Converting to speech..."):
                    audio_file = assistant.text_to_speech(response, selected_voice)
                    if audio_file:
                        st.audio(audio_file)
                        os.unlink(audio_file)
                    else:
                        st.error("Failed to generate voice response")

        # Display chat history
        if "chat_history" in st.session_state:
            st.subheader("Chat History")
            for q, a in st.session_state.chat_history:
                st.write("Q:", q)
                st.write("A:", a)
                st.write("---")


if __name__ == "__main__":
    main()
