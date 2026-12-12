import streamlit as st
import database
from datetime import date


def show_engagement_planner():

    st.title("💬 Engagement Planner")
    st.write("Organize and track your Instagram engagement activities.")
    st.divider()

    st.subheader("➕ Create New Task")

    with st.form("engagement_form"):

        title = st.text_input(
            "Task Title",
            placeholder="Example: Reply to comments"
        )

        description = st.text_area(
            "Task Description",
            placeholder="Describe your engagement activity..."
        )

        task_date = st.date_input(
            "Task Date",
            value=date.today()
        )

        submitted = st.form_submit_button("➕ Add Task")

        if submitted:

            if title.strip():
                database.save_engagement_task(
                    title,
                    description,
                    task_date.isoformat()
                )

                st.success("Task added successfully!")
                st.rerun()

            else:
                st.warning("Please enter a task title.")

    st.divider()

    st.subheader("📋 Your Engagement Tasks")

    tasks = database.get_engagement_tasks()

    if not tasks:
        st.info("No engagement tasks found.")
        return

    for task in tasks:

        task_id, title, description, task_date, status, created = task

        with st.expander(f"📝 {title} | {status}"):

            st.write("**Description:**")
            st.write(description or "No description")

            st.write(f"**Task Date:** {task_date}")
            st.write(f"**Created:** {created}")
            st.write(f"**Status:** {status}")

            if status == "Pending":

                if st.button(
                    "✅ Mark as Completed",
                    key=f"complete_{task_id}"
                ):
                    database.update_engagement_status(
                        task_id, "Completed"
                    )
                    st.success("Task completed!")
                    st.rerun()

            if st.button(
                "🗑️ Delete Task",
                key=f"delete_task_{task_id}"
            ):
                database.delete_engagement_task(task_id)
                st.success("Task deleted!")
                st.rerun()
