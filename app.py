import streamlit as st
from yt_dlp import YoutubeDL
import io
import requests

st.title("📥 YouTube / Dailymotion Downloader")

url = st.text_input("Enter Video URL:")

# Quality options
quality = st.selectbox(
    "Choose Format",
    ["Best Quality", "Audio Only (MP3)", "720p Video", "480p Video"]
)

if st.button("Download"):
    if url:
        try:
            st.write("⏳ Fetching video info...")

            # Format mapping
            format_map = {
                "Best Quality": "best",
                "Audio Only (MP3)": "bestaudio/best",
                "720p Video": "bestvideo[height<=720]+bestaudio/best",
                "480p Video": "bestvideo[height<=480]+bestaudio/best",
            }

            ydl_opts = {"format": format_map[quality], "quiet": True}
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                video_url = info["url"]

            st.image(info.get("thumbnail", ""), width=300)
            st.write(f"**Title:** {info['title']}")

            # Get file size from headers
            response = requests.get(video_url, stream=True)
            total_size = int(response.headers.get("content-length", 0))

            video_bytes = io.BytesIO()
            progress = st.progress(0)
            downloaded = 0

            for chunk in response.iter_content(chunk_size=1024*256):  # 256KB
                if chunk:
                    video_bytes.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = int(downloaded * 100 / total_size)
                        progress.progress(min(percent, 100))

            video_bytes.seek(0)

            ext = "mp3" if "Audio" in quality else "mp4"
            st.download_button(
                label=f"⬇️ Download {quality}",
                data=video_bytes,
                file_name=f"{info['title']}.{ext}",
                mime="audio/mpeg" if ext == "mp3" else "video/mp4"
            )

            st.success("✅ Download Completed!")

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("⚠️ Please enter a valid video link.")
