import streamlit as st
import requests

st.title("🗑🚮Waste Management♻")

st.markdown("### Choose input method:")
input_method = st.radio("Select image input method:", ["📷 Take a Picture", "📁 Upload from Device"])

img_byt = None  # initialize

if input_method == "📷 Take a Picture":
    cam = st.camera_input("Capture an image")
    if cam:
        img_byt = cam.getvalue()
        st.image(img_byt, caption="📸 Captured Image")

elif input_method == "📁 Upload from Device":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        img_byt = uploaded_file.read()
        st.image(img_byt, caption="📁 Uploaded Image")

# Send to backend if image is available
if img_byt:
    st.markdown("---")
    st.write("Sending image to backend...")

    try:
        # Send image to FastAPI backend
        res = requests.post("http://127.0.0.1:8000/predict", files={"file": ("image.jpg", img_byt)})
        response = res.json()
        st.success("✅ Prediction received!")
        st.write("*Predicted Waste Type:*", response.get("predicted_type", "Unknown"))
    except Exception as e:
        st.error(f"🚫 Error connecting to backend: {e}")

