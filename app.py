import streamlit as st
import PyPDF2
import google.generativeai as genai

# Streamlit के Secrets से सुरक्षित तरीके से API Key लेना
api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=api_key)

st.set_page_config(page_title="PDF AI Analyzer", layout="wide")
st.title("📚 PDF Crux & PYQ Generator")

uploaded_file = st.file_uploader("PDF फाइल अपलोड करें", type="pdf")

if uploaded_file is not None:
    # 1. PDF से टेक्स्ट निकालना
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    
    # 2. AI के साथ प्रोसेसिंग
    if st.button("🚀 क्रक्स और सवाल निकालें"):
        model = genai.GenerativeModel('gemini-pro')
        prompt = f"""
        आप एक सरकारी एग्जाम एक्सपर्ट हैं। नीचे दिए गए टेक्स्ट का:
        1. एक छोटा और दमदार सारांश (Crux) लिखें जो परीक्षा के लिए ज़रूरी हो।
        2. इस पर आधारित SSC CGL/CET लेवल के 5 MCQ (PYQ स्टाइल में) तैयार करें और उनके सही उत्तर भी दें।
        
        टेक्स्ट: {text[:8000]} 
        """
        
        with st.spinner('AI प्रोसेसिंग कर रहा है...'):
            try:
                response = model.generate_content(prompt)
                st.markdown("### 📝 विश्लेषण रिपोर्ट:")
                st.write(response.text)
            except Exception as e:
                st.error(f"कुछ गड़बड़ हुई: {e}")
