import streamlit as st
import cv2
import numpy as np
from datetime import datetime

st.set_page_config(page_title="ISL Capture Tool", layout="centered")

st.title("📸 Indian Sign Language Capture Tool")
st.write("Press **SPACEBAR** to capture an image of your hand sign.")

# --- Using Streamlit's key event handler ---
key = st.text_input("Click here and press SPACEBAR to capture:", "")

# Initialize camera
camera = cv2.VideoCapture(0)

FRAME_WINDOW = st.image([])

captured = False
captured_image = None

st.write("🔴 Camera is ON. Show your hand sign!")

while camera.isOpened():
    ret, frame = camera.read()

    if not ret:
        st.error("Failed to access camera.")
        break

    frame = cv2.flip(frame, 1)  # mirror the image
    FRAME_WINDOW.image(frame, channels="BGR")

    # Detect spacebar press
    if key == " " and not captured:
        captured = True
        captured_image = frame.copy()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_path = f"captured_{timestamp}.jpg"
        cv2.imwrite(save_path, captured_image)

        st.success(f"✅ Image Captured! Saved as `{save_path}`")
        st.image(captured_image, caption="Captured Image", channels="BGR")

        break  

camera.release()
