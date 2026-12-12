import streamlit as st
from pathlib import Path
from datetime import datetime

import database
from caption_manager import show_caption_manager
from hashtag_manager import show_hashtag_manager
from media_manager import show_media_manager
from scheduler import show_scheduler
from engagement import show_engagement_planner
import os

if not os.getenv("STREAMLIT_CLOUD"):
    from browser_tools import show_browser_tools


st.set_page_config(
    page_title="Instagram Bot",
    page_icon="📸",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #171329, #241b3d, #302044);
    color: white;
}

[data-testid="stSidebar"] {
    background: #19152b;
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #ffb6d9;
}

.subtitle {
    color: #c9bddb;
    font-size: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #39294f, #56345f);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #72517e;
    margin-bottom: 12px;
}

.metric-number {
    font-size: 30px;
    font-weight: bold;
    color: #ffb6d9;
}

.metric-label {
    font-size: 14px;
    color: #e2d5ed;
}

.section-card {
    background: #302644;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #584269;
    margin-bottom: 15px;
}

.stButton > button {
    background: linear-gradient(90deg, #d76ca7, #9c70d8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #e88abb, #b18ae8);
    color: white;
}
</style>
""", unsafe_allow_html=True)


def get_dashboard_statistics():

    captions = len(database.get_captions())
    hashtags = len(database.get_hashtags())
    scheduled = len(database.get_scheduled_posts())

    tasks = database.get_engagement_tasks()
    pending_tasks = sum(
        1 for task in tasks if task[4] == "Pending"
    )

    upload_folder = Path(__file__).parent / "uploads"
    upload_folder.mkdir(exist_ok=True)

    media_files = [
        file for file in upload_folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in [
            ".jpg", ".jpeg", ".png", ".webp", ".mp4", ".mov"
        ]
    ]

    return {
        "captions": captions,
        "hashtags": hashtags,
        "scheduled": scheduled,
        "pending_tasks": pending_tasks,
        "media": len(media_files)
    }


with st.sidebar:

    st.markdown("## 📸 InstaBot")
    st.caption("Social Media Management")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "✍️ Caption Manager",
            "🔎 Hashtag Research",
            "🖼️ Media Manager",
            "📅 Post Scheduler",
            "💬 Engagement Planner",
            "🌐 Browser Tools"
        ]
    )

    st.divider()
    st.caption("Instagram Management System")
    st.caption("Version 1.0")


if page == "🏠 Dashboard":

    stats = get_dashboard_statistics()

    st.markdown(
        '<div class="main-title">Welcome to InstaBot 👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Manage your Instagram content in one place.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")


    col1, col2, col3 = st.columns(3)

    metrics = [
        (col1, "📝", stats["captions"], "Saved Captions"),
        (col2, "🏷️", stats["hashtags"], "Hashtag Collections"),
        (col3, "📸", stats["media"], "Uploaded Media")
    ]

    for col, icon, value, label in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div>{icon}</div>
                <div class="metric-number">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)


    col4, col5 = st.columns(2)

    metrics2 = [
        (col4, "📅", stats["scheduled"], "Scheduled Posts"),
        (col5, "💬", stats["pending_tasks"], "Pending Tasks")
    ]

    for col, icon, value, label in metrics2:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div>{icon}</div>
                <div class="metric-number">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()


    st.markdown("## ✨ Quick Actions")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="section-card">
            <h3>✍️ Caption Manager</h3>
            <p>Create and save attractive captions.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="section-card">
            <h3>🔎 Hashtag Research</h3>
            <p>Generate and organize hashtag ideas.</p>
        </div>
        """, unsafe_allow_html=True)

    c3, c4 = st.columns(2)

    with c3:
        st.markdown("""
        <div class="section-card">
            <h3>🖼️ Media Manager</h3>
            <p>Upload and preview images and videos.</p>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="section-card">
            <h3>📅 Post Scheduler</h3>
            <p>Organize your upcoming publishing plans.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.success("Your Instagram management dashboard is ready!")

    st.caption(
        "Statistics are retrieved directly from your SQLite database."
    )


elif page == "✍️ Caption Manager":
    show_caption_manager()


elif page == "🔎 Hashtag Research":
    show_hashtag_manager()


elif page == "🖼️ Media Manager":
    show_media_manager()


elif page == "📅 Post Scheduler":
    show_scheduler()


elif page == "💬 Engagement Planner":
    show_engagement_planner()


elif page == "🌐 Browser Tools":
    if os.getenv("STREAMLIT_CLOUD"):
        st.warning("Browser Tools are available only when running the application locally.")
    else:
        show_browser_tools()


st.divider()

st.caption(
    f"InstaBot | Social Media Management | {datetime.now().year}"
)
