# **Mrttika Mitro (Soil Friend) 🌿**

**Mrttika Mitro** is an intelligent, user-friendly web application designed to empower farmers by providing instant soil analysis and fertilizer recommendations through the power of generative AI. By simply uploading a photo of soil, users receive actionable advice in their native language, bridging the gap between traditional farming and modern technology.

### **📸 Application Demo & Preview**

Since a live hosting environment is not available, this animated GIF demonstrates the full functionality of the application, from language selection to final analysis.

![app demonstration.gif](assets/demo.gif)

## **🎯 The Problem**

In many agricultural communities, farmers rely on traditional knowledge for soil management, which can lead to inefficient fertilizer use, increased costs, and lower crop yields. Scientific soil testing is often inaccessible or expensive. **Mrttika Mitro** aims to solve this by providing a free, immediate, and easy-to-use first-step analysis tool.

## **⭐ Key Features**

* **AI-Powered Soil Analysis:** Leverages Google's Gemini-1.5-Flash model to provide a detailed analysis of soil type and potential nutrient deficiencies from a single image.  
* **Actionable Recommendations:** Delivers specific fertilizer recommendations (both organic and chemical) and soil health advice.  
* **Bilingual Interface:** A fully functional language toggle switches the entire user interface between **English** and **Bengali (বাংলা)**, ensuring accessibility for the target audience.  
* **Simple & Intuitive UI:** Built with Streamlit for a clean, responsive, and easy-to-navigate user experience on both desktop and mobile devices.  
* **Secure API Key Handling:** Uses a .env file to manage the Google API key securely, following best practices.

## **🛠️ Technology Stack**

* **Frontend:** [Streamlit](https://streamlit.io/)  
* **Backend & Core Logic:** [Python](https://www.python.org/)  
* **Generative AI:** [Google Gemini API](https://ai.google.dev/)  
* **Image Processing:** [Pillow (PIL Fork)](https://www.google.com/search?q=https://python-pillow.org/)  
* **Dependencies:** google-generativeai, python-dotenv

## **📂 Project Structure**

mrittika-mitro/  
│  
├── assets/                 \# Folder for images and GIFs  
│   └── demo.gif            \# The application demo GIF  
├── .venv/                  \# Virtual environment folder  
├── app.py                  \# Main Streamlit application script  
├── .env                    \# Environment variables file (API Key)  
├── requirements.txt        \# List of Python dependencies  
└── README.md               \# This file

## **🚀 Getting Started**

Follow these instructions to set up and run the project on your local machine.

### **Prerequisites**

* Python 3.9 or higher  
* A Google API key from [Google AI Studio](https://aistudio.google.com/)

### **Installation & Setup**

1. **Clone the Repository:**  
   git clone \[https://github.com/your-username/mrittika-mitro.git\](https://github.com/your-username/mrittika-mitro.git)  
   cd mrittika-mitro

2. **Create and Activate a Virtual Environment:**  
   * **Windows:**  
     python \-m venv .venv  
     .\\.venv\\Scripts\\activate

   * **macOS / Linux:**  
     python3 \-m venv .venv  
     source .venv/bin/activate

3. **Install Dependencies:**  
   pip install \-r requirements.txt

4. **Set Up Environment Variables:**  
   * Create a new file named .env in the root of the project folder.  
   * Add your Google API key to this file as shown below:  
     GOOGLE\_API\_KEY="YOUR\_GOOGLE\_API\_KEY\_HERE"

### **Running the Application**

1. **Launch the Streamlit App:**  
   streamlit run app.py

2. Your web browser will automatically open to the application's local address.

## **💡 How to Use**

1. The interface will load in English by default. Use the **বাংলা** button at the top-right to switch to Bengali.  
2. Click the "Upload a clear picture of your soil..." button to select an image file from your device.  
3. Once the image is uploaded and displayed, click the "Analyze Soil" button.  
4. Wait a few moments for the AI to process the image.  
5. The analysis and recommendations will be displayed on the screen in Bengali.

## **🔮 Future Scope**

As outlined in the project's design documents, future enhancements could include:

* **Location-Awareness:** Providing region-specific crop and soil advice.  
* **Analysis History:** Allowing users to save past analyses to track soil health.  
* **Pest & Disease Identification:** Extending the AI's capabilities to identify plant diseases.

*This project was created to demonstrate skills in Python, Streamlit, and the integration of modern AI APIs into practical, user-centric applications.*