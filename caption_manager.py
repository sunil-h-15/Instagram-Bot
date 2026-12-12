import streamlit as st
import database

def show_caption_manager():

    st.title("✍️ Caption Manager")
    st.write("Create and manage your Instagram captions.")

    st.divider()

    st.subheader("➕ Create New Caption")

    with st.form("caption_form"):
        title = st.text_input("Caption Title")

        category = st.selectbox(
            "Select Category",
            ["Travel", "Food", "Technology", "Lifestyle", "Business", "Other"]
        )

        caption = st.text_area(
            "Write Your Caption",
            height=150,
            placeholder="Write your Instagram caption here..."
        )

        submitted = st.form_submit_button("💾 Save Caption")

        if submitted:
            if title.strip() and caption.strip():
                database.save_caption(title, caption, category)
                st.success("Caption saved successfully!")
                st.rerun()
            else:
                st.warning("Please enter both title and caption.")

    st.divider()

    st.subheader("🔎 Search Captions")

    keyword = st.text_input(
        "Search by title, caption or category",
        placeholder="Enter a keyword..."
    )

    if keyword.strip():
        captions = database.search_captions(keyword)
    else:
        captions = database.get_captions()

    st.subheader("📚 Saved Captions")

    if not captions:
        st.info("No captions found. Create your first caption!")
        return

    for item in captions:

        caption_id, title, content, category, created_at = item

        with st.expander(f"📝 {title} | {category}"):

            st.caption(f"Created: {created_at}")
            st.write(content)

            st.code(content, language=None)

            # Edit caption
            with st.form(f"edit_{caption_id}"):

                new_title = st.text_input(
                    "Edit Title",
                    value=title
                )

                new_category = st.selectbox(
                    "Edit Category",
                    ["Travel", "Food", "Technology", "Lifestyle", "Business", "Other"],
                    index=["Travel", "Food", "Technology", "Lifestyle", "Business", "Other"].index(category)
                    if category in ["Travel", "Food", "Technology", "Lifestyle", "Business", "Other"]
                    else 5
                )

                new_content = st.text_area(
                    "Edit Caption",
                    value=content,
                    height=120
                )

                update = st.form_submit_button("✏️ Update Caption")

                if update:
                    if new_title.strip() and new_content.strip():
                        database.update_caption(
                            caption_id,
                            new_title,
                            new_content,
                            new_category
                        )
                        st.success("Caption updated!")
                        st.rerun()
                    else:
                        st.warning("Title and caption cannot be empty.")

            if st.button("🗑️ Delete Caption", key=f"delete_{caption_id}"):

                database.delete_caption(caption_id)
                st.success("Caption deleted!")
                st.rerun()
