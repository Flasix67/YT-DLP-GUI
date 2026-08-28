import tkinter as tk
import yt_dlp
import imageio_ffmpeg
import time

url = None

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
output_path = r'C:\YOUR_PATH\%(title)s.%(ext)s'

ydl_opts = {
    'ffmpeg_location': ffmpeg_path, 
    'format': 'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720]',
    'outtmpl': output_path,
    'merge_output_format': 'mp4',
    'postprocessor_args': ['-movflags', '+faststart'],
    'noplaylist': True
}

def yt_dlp_download() :
    url = inputzone.get()
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            text.configure(text="Please wait...", fg="white")
            time.sleep(1)
            ydl.download([url])
            text.configure(text="Done!", fg="green")

            return info.get('width', 0), info.get('height', 0), info.get('duration', 0)

root = tk.Tk()
root.configure(bg="#1f1f1f")
root.title("yt-dlp GUI")
root.geometry("650x350")

label = tk.Label(root, text="YT-DLP", font=("Arial", 14), background="#1f1f1f", fg="white")
label.pack(pady=30)

inputzone = tk.Entry(root, width=40, background="gray20", fg="white")
inputzone.pack(pady=45)

text = tk.Label(root, text="Paste link of video from YouTube", font=("Arial", 10), background="#1f1f1f", fg="white")
text.pack(pady=0)

btn = tk.Button(root, text="Download", command=yt_dlp_download, height=2, width=20, background="gray20", fg="white")
btn.pack(pady=35)

root.mainloop()