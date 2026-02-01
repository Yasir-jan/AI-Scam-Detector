import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Scam Detector Pakistan", page_icon="🕵️‍♂️", layout="centered")

# --- SIDEBAR (Security Tips) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/6400/6400300.png", width=100)
    st.title("🛡️ Safety Tips")
    st.info("1. Never share your OTP with anyone.")
    st.info("2. Do not click on unknown links.")
    st.info("3. Verify the sender (e.g., 3737 for Easypaisa).")
    st.divider()
    st.write("Developed by:")
    st.markdown("**Yasir Jan (Future AI Expert)**")

# --- API KEY SETUP ---
# Paste your Google Gemini API Key here
MY_API_KEY = "YOUR_GOOGLE_GEMINI_API_KEY"

# --- MAIN UI ---
st.title("🕵️‍♂️ AI Scam Detector")
st.markdown("### 🇵🇰 Pakistan's No.1 Fraud Detection System")
st.write("Paste the message or upload a Image to verify if it's Real or Fake.")

# --- TABS ---
tab1, tab2 = st.tabs(["Check Text Message", "Upload Image"])

# --- TAB 1: TEXT CHECKING ---
with tab1:
    # Text Input Area with Placeholder
    user_message = st.text_area("Paste Message Here:", height=150, placeholder="Example: You have received PKR 5,000 from Easypaisa via 3737. New Balance...")
    
    if st.button("Check Now", type="primary"):
        if not user_message:
            st.warning("Please enter a message first! ")
        else:
            try:
                # Configure Gemini AI
                genai.configure(api_key=MY_API_KEY)
                model = genai.GenerativeModel("gemini-2.5-flash")
                
                # Instruction for the AI model
                instruction = f"""
                You are a Cyber Security Expert. Analyze this text: "{user_message}".
                If it's a SCAM (fake lottery, BISP, money request), start with "⚠️ SCAM ALERT".
                If SAFE, start with "✅ SAFE".
                Explain the reason in simple English.
                """
                
                with st.spinner("AI is Analyzing..."):
                    response = model.generate_content(instruction)
                    
                # Display Result
                if "SCAM" in response.text:
                    st.error(response.text)
                else:
                    st.success(response.text)
            except Exception as e:
                st.error(f"Error: {e}")

# --- TAB 2: IMAGE CHECKING ---
with tab2:
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        # Display the uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", width=300) 
        
        if st.button("🔍 Scan Image", type="primary"):
            try:
                genai.configure(api_key=MY_API_KEY)
                model = genai.GenerativeModel("gemini-2.5-flash")
                
                # Prompt for Image Analysis
                prompt = """
                Act as a Fraud Detection Expert. Analyze this image.
                Check for fake fonts, editing errors, or suspicious offers.
                If it looks like a fake payment receipt or scam message, say "⚠️ SCAM / FAKE".
                If it looks genuine, say "✅ SEEMS SAFE".
                Explain the reason in simple English.
                """
                
                with st.spinner("Scanning Image pixels... 🕵️‍♂️"):
                    # Sending both Prompt and Image to Gemini
                    response = model.generate_content([prompt, image])
                    
                st.write("---")
                if "SCAM" in response.text or "FAKE" in response.text:
                    st.error(response.text)
                else:
                    st.success(response.text)
                    
            except Exception as e:
                st.error(f"Error: {e}")