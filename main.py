import instaloader


loader = instaloader.Instaloader(
    download_comments=False,
    download_geotags=False,
    download_pictures=False,
    download_video_thumbnails=False,
    save_metadata=False,
)

# You must put a real Instagram post URL here
url = "https://www.instagram.com/p/DOWMO6iDpJO/" 

shortcode = url.split('/')[-2]

try:
    # Corrected from .content to .context
    post = instaloader.Post.from_shortcode(loader.context, shortcode)
    
    # This will create a folder named "Cxyz123" (or whatever the shortcode is)
    # if it doesn't already exist.
    loader.download_post(post, target=shortcode)
    print(f"Successfully downloaded post to folder: {shortcode}")

except Exception as e:
    print(f"Something went wrong: {e}")


