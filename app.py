import requests
import streamlit as st
import io
from yt_dlp import YoutubeDL

st.title("📥 Video Downloader with Progress")

url = st.text_input("Enter video URL:")

if st.button("Download"):
    if url:
        try:
            ydl_opts = {
                "format": "best",
                "quiet": True,
                "http_headers": {
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                }
            }
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                video_url = info["url"]

            st.image(info.get("thumbnail"), width=300)
            st.write(f"**Title:** {info['title']}")

            # Streaming download with progress
            response = requests.get(video_url, stream=True)
            total_size = int(response.headers.get("content-length", 0))
            video_bytes = io.BytesIO()
            progress = st.progress(0)
            downloaded = 0

            for chunk in response.iter_content(chunk_size=1024 * 256):
                if chunk:
                    video_bytes.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = int(downloaded * 100 / total_size)
                        progress.progress(min(percent, 100))

            video_bytes.seek(0)

            st.download_button(
                label="⬇️ Download Video",
                data=video_bytes,
                file_name=f"{info['title']}.mp4",
                mime="video/mp4"
            )
            st.success("✅ Download Completed!")

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
