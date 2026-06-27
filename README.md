# 🎬 AI Video & Script Translator (Advanced Mini)

Powered by **Gemini 3.5 Flash**, this tool provides high-quality video transcription and translation into multiple languages (default: Burmese). It features an advanced automated proxy system to ensure high reliability and bypass rate limits.

## 🚀 Key Features

- **Multimodal AI Transcription:** Uses Gemini 3.5 Flash to directly process video audio and generate accurate transcripts.
- **Universal Translation:** Supports translation from any source language to Burmese, English, Thai, Chinese, Japanese, and more.
- **Advanced Proxy System (New):**
  - **Auto-Discovery:** Automatically finds and utilizes available proxies (including Tor network).
  - **Strict 1:1 Mapping:** Each API Key is assigned a unique, dedicated proxy IP to prevent rate limiting and ensure consistency.
  - **Health Monitoring:** Automatically detects failed proxies and re-assigns new ones.
- **Local File Support:** Supports MP4, MKV, MOV video files and TXT, SRT, PDF, DOCX script files.
- **Clean UI:** A streamlined Streamlit interface for easy interaction.

## 🛠️ Technical Improvements

1. **Removed YouTube Integration:** Focused on high-performance local file processing for better stability and privacy.
2. **Optimized for Gemini 3.5 Flash:** Fully utilizes the latest AI model for faster and more natural translations.
3. **Strict Isolation:** Concurrent requests are isolated per API Key/Proxy pair to maintain high success rates.

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/emailtgo/burmese-ai-video-translator.git
   cd burmese-ai-video-translator
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## 🔑 Configuration

- Add your **Gemini API Keys** in the sidebar or via Streamlit Secrets.
- Select your **Target Language** from the dropdown menu.
- Upload your video or script and click **Start Translation**.

---
Developed for the Burmese AI Community. Powered by Gemini 3.5 Flash.
