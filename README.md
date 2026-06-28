# 🍳 Smart AI Chef - Recipe Generator

Smart AI Chef is a premium, modern Streamlit web application powered by the new official Google GenAI SDK and Gemini Vision models. Simply upload a picture of any dish, and the AI Chef will analyze the image, identify the food item, and generate a beautifully structured, step-by-step cooking recipe.

---

## 🌐 Live Demo

Want to see the project in action without running it locally? Open the deployed version here:

- [Live Project URL](https://ai-recipe-generator-adzelcykimsyxkgay2amqj.streamlit.app)

---

## ✨ Features

- 📸 **Image Recognition**: Instantly identifies dishes from photos using Gemini's multimodal capabilities (`gemini-2.5-flash` or `gemini-3.5-flash`).
- 🗂️ **Scroll-Free Tabbed UI**: The recipe is divided into clean, interactive tabs (**Ingredients**, **Instructions**, and **Chef's Secrets**) to minimize vertical scrolling and keep the interface compact.
- ⏱️ **Horizontal Quick Stats**: Displays Prep Time, Cook Time, Serving Size, and Difficulty in a clean horizontal grid.
- 🛒 **Interactive Checklist**: Mark off ingredients as you prepare them in real-time.
- 🔑 **Secure API Key Management**: Configuration is managed via local `.env` variables, keeping credentials out of public source files.
- 🧹 **Automatic Cleanup**: Temporary image storage is automatically cleaned up in a `finally` block, leaving no leftover files.

---

## 🛠️ Technology Stack

- **Framework**: Streamlit (with custom CSS injection and Outfit typography)
- **AI Backend**: Google GenAI SDK (`google-genai`)
- **Image Processing**: Pillow (`PIL`)
- **Configuration**: `python-dotenv`

---

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.10+ installed on your system.

### 1. Installation

Clone this repository to your local machine and install the required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Configure Credentials

1. Rename `.env.template` to `.env` in the root folder of your project:
   ```bash
   mv .env.template .env
   ```
2. Open the `.env` file and replace the placeholder with your Gemini API key from [Google AI Studio](https://aistudio.google.com/app/api-keys):
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

### 3. Run the App

Start the Streamlit application local development server:

```bash
python -m streamlit run app.py
```

Open your browser and navigate to `http://localhost:8501`.

---

## ☁️ Deployment

This project is configured to deploy easily for free on **Streamlit Community Cloud** or **Hugging Face Spaces**.

For step-by-step instructions on deploying the application and setting up secrets in the cloud, please read the [DEPLOYMENT.md](DEPLOYMENT.md) guide.
