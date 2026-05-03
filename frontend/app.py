from __future__ import annotations
import requests
from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="Video Chat Frontend",
    page_icon="🎬",
    layout="wide",
)


UPLOAD_API_URL = ""
CHAT_API_URL = ""
UPLOAD_HEADERS = {}
CHAT_HEADERS = {}


def inject_styles() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(87, 147, 255, 0.16), transparent 28%),
                radial-gradient(circle at top right, rgba(27, 196, 165, 0.14), transparent 24%),
                linear-gradient(180deg, #08111f 0%, #0b1324 48%, #050b16 100%);
            color: #f4f7fb;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .hero {
            padding: 1.5rem 1.6rem;
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 20px;
            background: rgba(8, 16, 30, 0.72);
            box-shadow: 0 18px 40px rgba(0, 0, 0, 0.28);
            backdrop-filter: blur(14px);
            margin-bottom: 1.25rem;
        }

        .hero h1 {
            margin: 0;
            font-size: 2.1rem;
            line-height: 1.1;
        }

        .hero p {
            margin: 0.7rem 0 0;
            color: rgba(244, 247, 251, 0.8);
            font-size: 1rem;
        }

        .card {
            padding: 1.1rem 1.15rem;
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 18px;
            background: rgba(10, 18, 32, 0.78);
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.2);
            margin-bottom: 1rem;
        }

        .muted {
            color: rgba(244, 247, 251, 0.68);
            font-size: 0.95rem;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
        }

        .stTabs [data-baseweb="tab"] {
            background: rgba(255, 255, 255, 0.04);
            border-radius: 999px;
            padding: 0.7rem 1rem;
            border: 1px solid rgba(255, 255, 255, 0.06);
        }

        .stTabs [aria-selected="true"] {
            box-shadow: 0 4px 12px rgba(91, 140, 255, 0.4);
        }

        .stFileUploader {
            background: rgba(255, 255, 255, 0.03);
            border-radius: 16px;
            padding: 0.5rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_hero() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>Video Chat Assistant</h1>
            <p>Upload a video, preview it, and switch to chat once the backend is connected.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def get_file_suffix(filename: str) -> str:
    return Path(filename).suffix.lower()


def render_upload_tab() -> None:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Upload video")
    st.write("Choose a file, preview it locally, and then call the upload API when it is ready.")

    uploaded_video = st.file_uploader(
        "Select a video file",
        type=["mp4", "mov", "mkv", "webm", "avi"],
        accept_multiple_files=False,
    )

    if uploaded_video is not None:
        st.session_state["selected_video_name"] = uploaded_video.name
        st.session_state["selected_video_bytes"] = uploaded_video.getvalue()
        st.session_state["selected_video_type"] = uploaded_video.type

        st.video(uploaded_video)
        st.caption(f"Ready to upload: {uploaded_video.name}")

        upload_clicked = st.button("Upload video", type="primary", use_container_width=True)

        if upload_clicked:
            with st.spinner("Uploading video..."):
                st.session_state["upload_in_progress"] = True
                st.session_state["upload_status"] = "Uploading"
                response = requests.post(
    "http://localhost:8000/video_upload",
    files={
        "video": (
            uploaded_video.name,
            uploaded_video.getvalue(),
            uploaded_video.type
        )
    }
)
                st.session_state["uploaded_video_name"] = uploaded_video.name
                st.session_state["uploaded_video_bytes"] = uploaded_video.getvalue()
                st.session_state["upload_in_progress"] = False
                st.session_state["upload_status"] = "Uploaded"
                st.success("Video uploaded successfully.")
    else:
        st.info("Upload a video to preview it here.")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Upload state")
    if st.session_state.get("upload_status"):
        st.write(f"Status: {st.session_state['upload_status']}")
    else:
        st.write("Status: Waiting for a video")

    if st.session_state.get("upload_in_progress"):
        st.progress(0.55)
        st.caption("Processing upload...")
    st.markdown('</div>', unsafe_allow_html=True)


def render_chat_tab() -> None:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Chat with the AI")
    st.write("This view is ready for the uploaded-video chat API integration.")

    if st.session_state.get("uploaded_video_name"):
        st.success(f"Active video: {st.session_state['uploaded_video_name']}")

    user_message = st.text_input("Ask a question about the video", placeholder="What happened in the middle of the video?")
    send_clicked = st.button("Send message", type="primary", use_container_width=False)

    if send_clicked and user_message.strip():
        with st.spinner("Sending message to the backend..."):
            try:
                # Get chat history
                chat_history = st.session_state.get("chat_history", [])
                
                # Create payload for backend
                payload = {
                    "question": user_message,
                    "chat_history": chat_history
                }
                
                # Send to backend API
                response = requests.post(
                    "http://localhost:8000/user_query",
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Update chat history
                    st.session_state.setdefault("chat_history", []).append(
                        {"role": "user", "text": user_message.strip()}
                    )
                    st.session_state["chat_history"].append(
                        {"role": "assistant", "text": result["response"]}
                    )
                    st.success("Message sent successfully!")
                    st.rerun()
                else:
                    st.error(f"Backend error: {response.content}")
            except Exception as e:
                st.error(f"Failed to send message: {e}")
    
    # Display chat history
    if st.session_state.get("chat_history"):
        st.divider()
        for item in st.session_state["chat_history"]:
            role_label = "You" if item["role"] == "user" else "AI"
            st.markdown(f"**{role_label}:** {item['text']}")

    st.markdown('</div>', unsafe_allow_html=True)


def main() -> None:
    if "upload_status" not in st.session_state:
        st.session_state["upload_status"] = "Waiting for a video"
    if "upload_in_progress" not in st.session_state:
        st.session_state["upload_in_progress"] = False

    inject_styles()
    show_hero()

    tabs = st.tabs(["Upload Video", "Chat with AI"])

    with tabs[0]:
        render_upload_tab()

    with tabs[1]:
        render_chat_tab()


if __name__ == "__main__":
    main()
