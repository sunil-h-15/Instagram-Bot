import streamlit as st
import database
from datetime import date, time


def show_scheduler():

    st.title("📅 Instagram Post Scheduler")
    st.write("Plan and organize your upcoming Instagram posts.")
    st.divider()

    st.subheader("➕ Schedule a New Post")

    with st.form("schedule_post_form"):

        title = st.text_input("Post Title")

        caption = st.text_area(
            "Post Caption",
            height=120,
            placeholder="Write your Instagram caption..."
        )

        col1, col2 = st.columns(2)

        with col1:
            scheduled_date = st.date_input(
                "Select Posting Date",
                value=date.today()
            )

        with col2:
            scheduled_time = st.time_input(
                "Select Posting Time",
                value=time(10, 30)
            )

        media_path = st.text_input(
            "Media File Path (Optional)",
            placeholder="Example: uploads/photo.jpg"
        )

        submitted = st.form_submit_button(
            "📅 Save Scheduled Post"
        )

        if submitted:

            if not title.strip() or not caption.strip():
                st.warning("Please enter both title and caption.")

            elif scheduled_date < date.today():
                st.warning("Please select today or a future date.")

            else:
                database.save_scheduled_post(
                    title,
                    caption,
                    scheduled_date.isoformat(),
                    scheduled_time.strftime("%H:%M"),
                    media_path.strip()
                )

                st.success("Post scheduled successfully!")
                st.rerun()

    st.divider()

    st.subheader("📚 Your Scheduled Posts")

    posts = database.get_scheduled_posts()

    if not posts:
        st.info("No scheduled posts found.")
        return

    st.write(f"Total Scheduled Posts: **{len(posts)}**")

    for post in posts:

        post_id, title, caption, post_date, post_time, media, status, created = post

        with st.expander(f"📌 {title} | {post_date} at {post_time}"):

            st.write("**Caption:**")
            st.write(caption)

            st.write(f"**Status:** {status}")
            st.write(f"**Created:** {created}")

            if media:
                st.write(f"**Media:** {media}")

            if st.button(
                "🗑️ Delete Post",
                key=f"delete_post_{post_id}"
            ):
                database.delete_scheduled_post(post_id)
                st.success("Scheduled post deleted!")
                st.rerun()
