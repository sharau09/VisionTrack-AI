import os
import requests
import streamlit as st

st.set_page_config(page_title="VisionTrack AI", page_icon="🎯", layout="wide")
st.title("🎯 VisionTrack AI")
st.caption("Visual asset intelligence • Detection • Tracking • Zone monitoring")
api_url = os.getenv("VISIONTRACK_API_URL", "http://localhost:8000")
try:
    health = requests.get(f"{api_url}/health", timeout=3).json()
    st.success(f"API online · Model: {health['model']}")
except requests.RequestException:
    st.warning("API is not reachable. Start the FastAPI service to run inference.")

mode = st.radio("Analysis mode", ["Image detection", "Video tracking"], horizontal=True)
extensions = ["jpg", "jpeg", "png", "webp"] if mode.startswith("Image") else ["mp4", "avi", "mov", "mkv"]
uploaded = st.file_uploader("Upload authorized image or video footage", type=extensions)
if uploaded and st.button("Run vision analysis", type="primary"):
    endpoint = "/v1/detect" if mode.startswith("Image") else "/v1/track"
    with st.spinner("Running model inference..."):
        try:
            response = requests.post(
                f"{api_url}{endpoint}",
                files={"file": (uploaded.name, uploaded.getvalue(), uploaded.type or "application/octet-stream")},
                timeout=300
            )
            response.raise_for_status()
            result = response.json()
            if mode.startswith("Image"):
                st.metric("Objects detected", result["count"])
                st.dataframe(result["detections"], use_container_width=True)
            else:
                st.metric("Frames processed", result["frames_processed"])
                st.json(result["frames"][:10])
                st.caption("Showing the first 10 frame records. Track IDs are temporary, not permanent asset identities.")
        except requests.RequestException as exc:
            st.error(f"Analysis failed: {exc}")
