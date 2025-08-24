import streamlit as st
from yt_dlp import YoutubeDL
import os
import time

st.title("📥 Video Downloader (YouTube, Facebook, Dailymotion, etc.)")

# (1) User se video URL input
url = st.text_input("Enter Video URL:")

# (2) Agar user "Download" button dabaye
if st.button("Download"):
    if url:
        try:
            st.write("⏳ Fetching video info...")

            # (3) yt_dlp options set karna
            ydl_opts = {
                "format": "best",  # Best quality video + audio
                "outtmpl": "temp_video.%(ext)s",  # (4) temp file banegi server pe
                "quiet": True
            }

            # (5) Video info extract karna (download nahi karna abhi)
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                title = info.get("title", "video")
                thumbnail = info.get("thumbnail")
                ext = info.get("ext", "mp4")

            # (6) Thumbnail aur title show karna
            if thumbnail:
                st.image(thumbnail, width=300)
            st.write(f"**Title:** {title}")

            st.write("⏳ Downloading video... Please wait")

            # (7) Ab video download karega server ke disk pe
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            file_path = f"temp_video.{ext}"

            # (8) Agar file mil gayi to user ko download button do
            if os.path.exists(file_path):
                with open(file_path, "rb") as f:
                    st.download_button(
                        label="⬇️ Download Video",
                        data=f,
                        file_name=f"{title}.{ext}",
                        mime="video/mp4"
                    )
                st.success("✅ Download ready!")

                # (9) Auto delete ka option: thoda delay ke baad delete
                time.sleep(20)  # 5 sec baad delete
                os.remove(file_path)

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

    else:
        st.warning("⚠️ Please enter a valid video link.")
