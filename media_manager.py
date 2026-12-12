import streamlit as st
from pathlib import Path
import shutil

UPLOAD_FOLDER = Path(__file__).parent / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = [
    ".jpg", ".jpeg", ".png", ".webp",
    ".mp4", ".mov"
]


def show_media_manager():

    st.title("🖼️ Media Manager")
    st.write("Upload and manage your Instagram photos and videos.")
    st.divider()

    st.subheader("📤 Upload Media")

    uploaded_files = st.file_uploader(
        "Choose images or videos",
        type=["jpg", "jpeg", "png", "webp", "mp4", "mov"],
        accept_multiple_files=True
    )

    if uploaded_files:
        for uploaded_file in uploaded_files:

            file_path = UPLOAD_FOLDER / Path(uploaded_file.name).name

            if file_path.exists():
                st.warning(f"{uploaded_file.name} already exists.")
                continue

            with open(file_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            st.success(f"{uploaded_file.name} uploaded successfully!")

    st.divider()

    st.subheader("📚 Uploaded Media Library")

    media_files = [
        file for file in UPLOAD_FOLDER.iterdir()
        if file.is_file() and file.suffix.lower() in ALLOWED_EXTENSIONS
    ]

    if not media_files:
        st.info("No media files uploaded yet.")
        return

    st.write(f"Total Media Files: **{len(media_files)}**")

    for file_path in media_files:

        with st.expander(f"📁 {file_path.name}"):

            file_size = file_path.stat().st_size / (1024 * 1024)

            st.caption(f"File size: {file_size:.2f} MB")

            if file_path.suffix.lower() in [
                ".jpg", ".jpeg", ".png", ".webp"
            ]:
                st.image(str(file_path), width="stretch")

            elif file_path.suffix.lower() in [".mp4", ".mov"]:
                st.video(str(file_path))

            if st.button(
                "🗑️ Delete Media",
                key=f"delete_{file_path.name}"
            ):
                file_path.unlink()
                st.success("Media deleted successfully!")
                st.rerun()
