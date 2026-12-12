
import streamlit as st
import database
import re


def generate_hashtag_ideas(topic):

    clean_topic = re.sub(r"[^a-zA-Z0-9]", "", topic)

    if not clean_topic:
        return []

    return [
        f"#{clean_topic}",
        f"#{clean_topic}Lovers",
        f"#{clean_topic}Daily",
        f"#{clean_topic}Community",
        f"#{clean_topic}Inspiration",
        f"#{clean_topic}Photography",
        f"#{clean_topic}Life",
        f"Explore{clean_topic}",
        f"{clean_topic}Goals",
        f"{clean_topic}World"
    ]


def show_hashtag_manager():

    st.title("🔎 Hashtag Research Manager")

    st.write(
        "Generate, organize and save hashtag ideas "
        "for your Instagram content."
    )

    st.divider()

    # Generate hashtags
    st.subheader("✨ Generate Hashtag Ideas")

    topic = st.text_input(
        "Enter your content topic",
        placeholder="Example: Travel, Food, Technology"
    )

    category = st.selectbox(
        "Select Category",
        ["Travel", "Food", "Technology", "Lifestyle", "Business", "Other"]
    )

    if st.button("🚀 Generate Hashtags"):

        if topic.strip():

            tags = generate_hashtag_ideas(topic)

            if tags:
                st.session_state.generated_hashtags = tags
                st.session_state.hashtag_category = category
                st.success("Hashtag ideas generated!")
            else:
                st.warning("Enter a valid topic.")

        else:
            st.warning("Please enter a topic.")

    # Display generated hashtags
    if "generated_hashtags" in st.session_state:

        st.subheader("🎯 Generated Hashtags")

        tags = st.session_state.generated_hashtags

        st.code(" ".join(tags), language=None)

        st.caption(
            "These are generated ideas, not live Instagram "
            "trend or popularity data."
        )

        if st.button("💾 Save Hashtags"):

            database.save_hashtags(
                st.session_state.hashtag_category,
                " ".join(tags)
            )

            st.success("Hashtags saved successfully!")

    st.divider()

    # Search saved hashtags
    st.subheader("🔍 Search Saved Hashtags")

    keyword = st.text_input(
        "Search by category or hashtag",
        key="hashtag_search"
    )

    if keyword.strip():
        saved = database.search_hashtags(keyword)
    else:
        saved = database.get_hashtags()

    st.subheader("📚 Saved Hashtag Collections")

    if saved:

        for item in saved:

            hashtag_id, saved_category, tags, created_at = item

            with st.expander(
                f"🏷️ {saved_category} | Collection #{hashtag_id}"
            ):

                st.caption(f"Created: {created_at}")

                st.code(tags, language=None)

                if st.button(
                    "🗑️ Delete Collection",
                    key=f"delete_hashtag_{hashtag_id}"
                ):

                    database.delete_hashtags(hashtag_id)

                    st.success("Collection deleted!")
                    st.rerun()

    else:

        st.info("No saved hashtag collections found.")
