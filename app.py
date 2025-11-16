import streamlit as st
import instaloader

st.title("📥 Instagram Post Downloader")
st.write("Enter the URL of an Instagram post to download its media using Instaloader.")

# Input box for Instagram URL
url = st.text_input("Paste Instagram Post URL")

# Create Instaloader object
loader = instaloader.Instaloader(
    download_comments=False,
    download_geotags=False,
    download_pictures=False,
    download_video_thumbnails=False,
    save_metadata=False,
)

# When user clicks the button
if st.button("Download"):
    if not url:
        st.error("❌ Please enter a valid Instagram post URL.")
    else:
        try:
            shortcode = url.split("/")[-2]

            with st.spinner("📥 Downloading... Please wait"):
                post = instaloader.Post.from_shortcode(loader.context, shortcode)
                loader.download_post(post, target=shortcode)

            st.success(f"✅ Successfully downloaded post in folder: **{shortcode}**")

        except Exception as e:
            st.error(f"❌ Something went wrong: {e}")
