import streamlit as st
import requests
from PIL import Image
import io
import numpy as np

# Configure page
st.set_page_config(
    page_title="UrbanSentinel Dashboard",
    page_icon="🛰️",
    layout="wide"
)

# Constants
API_URL = "http://127.0.0.1:8000/detect"

# Title and Description
st.title("🛰️ UrbanSentinel: Real-Time Change Detection")
st.markdown("""
Upload bi-temporal satellite imagery (Time T1 and Time T2) to detect urban changes.
The system uses a **Siamese U-Net** to identify new buildings and roads.
""")

# Sidebar
st.sidebar.header("Configuration")
alpha = st.sidebar.slider("Overlay Transparency", 0.0, 1.0, 0.5)

# Main Interface
col1, col2 = st.columns(2)

with col1:
    st.subheader("Time T1 (Before)")
    file_t1 = st.file_uploader("Upload T1 Image", type=["jpg", "png", "tif", "tiff"], key="t1")
    if file_t1:
        st.image(file_t1, use_column_width=True)

with col2:
    st.subheader("Time T2 (After)")
    file_t2 = st.file_uploader("Upload T2 Image", type=["jpg", "png", "tif", "tiff"], key="t2")
    if file_t2:
        st.image(file_t2, use_column_width=True)

# Inference Button
if st.button("Detect Changes", type="primary"):
    if file_t1 and file_t2:
        with st.spinner("Processing satellite imagery..."):
            try:
                # Prepare files for API
                # Reset file pointers to beginning
                file_t1.seek(0)
                file_t2.seek(0)
                
                # Use tuples (filename, file_object, content_type) for requests
                files = {
                    "file_t1": (file_t1.name, file_t1, file_t1.type),
                    "file_t2": (file_t2.name, file_t2, file_t2.type)
                }
                
                # Add alpha to params (FastAPI handles it as query param by default if not in body model)
                params = {"alpha": alpha}
                
                print(f"Sending request to {API_URL} with alpha={alpha}...")
                st.write(f"Sending request to `{API_URL}` with params=`{params}`...")
                response = requests.post(API_URL, files=files, params=params)
                st.write(f"Response Status: `{response.status_code}`")
                
                if response.status_code == 200:
                    # Display Result
                    result_image = Image.open(io.BytesIO(response.content))
                    st.success("Change Detection Complete!")
                    st.subheader("Change Detection Result (Red = New Construction)")
                    st.image(result_image, use_column_width=True)
                else:
                    st.error(f"Error: {response.text}")
                    print(f"API Error: {response.status_code} - {response.text}")
                    
            except requests.exceptions.ConnectionError as e:
                st.error(f"Could not connect to backend API at {API_URL}. Is the Docker container running?")
                print(f"Connection Error: {e}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
                print(f"Exception: {e}")
    else:
        st.warning("Please upload both T1 and T2 images.")

# Footer
st.markdown("---")
st.markdown("© 2024 UrbanSentinel Project | Powered by Siamese U-Net & FastAPI")
