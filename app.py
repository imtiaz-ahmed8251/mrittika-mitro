import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from PIL import Image

# --- Configuration ---
# Load environment variables from .env file
load_dotenv()

# Check if the API key is available
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("Error: GOOGLE_API_KEY not found. Please create a .env file and add your API key.")
    st.stop()

# Configure the Generative AI model
try:
    genai.configure(api_key=api_key)
except Exception as e:
    st.error(f"API Key configuration failed. Please check your key. Error: {e}")
    st.stop()


# --- AI Model Function ---
def get_gemini_response(input_prompt, image):
    """
    Sends the prompt and image to the Gemini model and returns the response.
    """
    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        response = model.generate_content([input_prompt, image])
        return response.text
    except Exception as e:
        st.error(f"An error occurred while analyzing the image: {e}")
        return None

# --- Text for Internationalization (i18n) ---
TEXTS = {
    'en': {
        'page_title': "Mrttika Mitr0",
        'toggle_button_label': 'বাংলা',
        'title': "🌿 Mrttika Mitro",
        'subtitle': "Get instant soil analysis and fertilizer recommendations by uploading a photo.",
        'uploader_label': "Upload a clear picture of your soil...",
        'image_caption': "Your Uploaded Soil Image",
        'analyze_button': "Analyze Soil",
        'spinner_text': "Analyzing your soil... Please wait.",
        'results_header': "🔬 Analysis & Recommendations",
        'error_no_response': "Failed to get a response. Please try again with a different image.",
        'warning_no_image': "Please upload an image before clicking 'Analyze Soil'.",
        'disclaimer': "Disclaimer: This is an AI-generated analysis and should be used for preliminary guidance. Always consult with a local agricultural officer for best results."
    },
    'bn': {
        'page_title': "মৃত্তিকা মিত্র",
        'toggle_button_label': 'English',
        'title': "🌿 মৃত্তিকা মিত্র",
        'subtitle': "মাটির ছবি আপলোড করে তাৎক্ষণিক বিশ্লেষণ এবং সারের সুপারিশ পান।",
        'uploader_label': "আপনার মাটির একটি পরিষ্কার ছবি আপলোড করুন...",
        'image_caption': "আপনার আপলোড করা মাটির ছবি",
        'analyze_button': "মাটি বিশ্লেষণ করুন",
        'spinner_text': "আপনার মাটি বিশ্লেষণ করা হচ্ছে... অনুগ্রহ করে অপেক্ষা করুন।",
        'results_header': "🔬 বিশ্লেষণ এবং সুপারিশ",
        'error_no_response': "একটি প্রতিক্রিয়া পেতে ব্যর্থ। অনুগ্রহ করে অন্য ছবি দিয়ে আবার চেষ্টা করুন।",
        'warning_no_image': "অনুগ্রহ করে 'মাটি বিশ্লেষণ করুন' বোতামে ক্লিক করার আগে একটি ছবি আপলোড করুন।",
        'disclaimer': "দাবিত্যাগ: এটি একটি AI-জেনারেটেড বিশ্লেষণ এবং প্রাথমিক নির্দেশনার জন্য ব্যবহার করা উচিত। সেরা ফলাফলের জন্য সর্বদা একজন স্থানীয় কৃষি কর্মকর্তার সাথে পরামর্শ করুন।"
    }
}

# --- Streamlit App Interface ---

# Initialize session state for language if it doesn't exist
if 'language' not in st.session_state:
    st.session_state.language = 'en' # Default to English

# Get the dictionary of texts for the current language
lang_texts = TEXTS[st.session_state.language]

# Set page configuration with the correct language title
st.set_page_config(page_title=lang_texts['page_title'], page_icon="🌿", layout="centered")

# --- Language Toggle Button ---
# Use columns to push the button to the right
_, col2 = st.columns([4, 1])
with col2:
    if st.button(lang_texts['toggle_button_label']):
        # Switch language and rerun the script to update the UI
        st.session_state.language = 'bn' if st.session_state.language == 'en' else 'en'
        st.rerun()

# --- Header ---
st.title(lang_texts['title'])
st.write(lang_texts['subtitle'])

# --- Image Upload ---
uploaded_file = st.file_uploader(lang_texts['uploader_label'], type=["jpg", "jpeg", "png"])
image = None

if uploaded_file is not None:
    # Open and display the uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption=lang_texts['image_caption'], use_container_width=True)

# --- Analysis Button and Logic ---
if st.button(lang_texts['analyze_button'], disabled=(image is None)):
    if image:
        with st.spinner(lang_texts['spinner_text']):
            # NOTE: The AI prompt remains in English for better model performance.
            # The prompt itself instructs the model to REPLY in Bengali.
            input_prompt = """
            You are an expert agronomist specializing in soil science for Bangladeshi agriculture. Your task is to analyze the user-provided soil image and provide a detailed, actionable recommendation in simple Bengali.

            Your response MUST be structured with the following sections:

            1.  **মাটির সম্ভাব্য ধরন (Probable Soil Type):** Based on the image's color, texture, and structure, describe the likely soil type (e.g., বেলে, দোআঁশ, এঁটেল).
            2.  **সম্ভাব্য পুষ্টির ঘাটতি (Potential Nutrient Deficiencies):** Infer potential nutrient deficiencies (like Nitrogen, Phosphorus, Potassium) based on visual cues.
            3.  **সারের সুপারিশ (Fertilizer Recommendations):** Provide specific advice on both organic (যেমন - গোবর, কম্পোস্ট) and chemical (যেমন - ইউরিয়া, টিএসপি, এমওপি) fertilizers. Suggest general application amounts and timings.
            4.  **বিশেষ পরামর্শ (Special Advice):** Offer other practical tips for improving soil health.

            Ensure the entire response is in easy-to-understand Bengali for a farmer.
            """

            # Get the response from the Gemini model
            response_text = get_gemini_response(input_prompt, image)

            # Display the results
            if response_text:
                st.subheader(lang_texts['results_header'])
                st.markdown(response_text)
            else:
                st.error(lang_texts['error_no_response'])
    else:
        st.warning(lang_texts['warning_no_image'])

# --- Footer ---
st.markdown("---")
st.info(lang_texts['disclaimer'])

