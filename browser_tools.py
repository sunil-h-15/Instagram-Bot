
import streamlit as st
import selenium_manager


def show_browser_tools():

    st.title("🌐 Instagram Browser Tools")
    st.write("Open and navigate Instagram using Google Chrome.")

    st.divider()

    st.subheader("🚀 Browser Controls")

    if st.button("🌍 Open Instagram", width="stretch"):
        try:
            selenium_manager.open_instagram()
            st.success("Instagram opened in Chrome!")
        except Exception as e:
            st.error(f"Browser error: {e}")

    if st.button("🔎 Open Instagram Explore", width="stretch"):
        try:
            selenium_manager.open_explore()
            st.success("Instagram Explore opened!")
        except Exception as e:
            st.error(f"Browser error: {e}")

    st.divider()

    st.subheader("👤 Open Instagram Profile")

    username = st.text_input(
        "Instagram Username",
        placeholder="Example: instagram"
    )

    if st.button("Open Profile", width="stretch"):
        try:
            selenium_manager.open_profile(username)
            st.success("Instagram profile opened!")
        except Exception as e:
            st.error(f"Browser error: {e}")

    st.divider()

    if st.button("❌ Close Chrome Browser", width="stretch"):
        try:
            selenium_manager.close_browser()
            st.success("Chrome browser closed!")
        except Exception as e:
            st.error(f"Browser error: {e}")
