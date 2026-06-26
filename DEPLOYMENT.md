# Deployment Guide - Smart AI Chef Recipe Generator

This guide explains how to deploy your Streamlit application to the web for free using **Streamlit Community Cloud** or **Hugging Face Spaces**.

---

## Method 1: Streamlit Community Cloud (Recommended & Free)

Streamlit Community Cloud connects directly to your GitHub repository and deploys your app automatically on push.

### Step 1: Push your Code to GitHub

1. Create a repository on GitHub (public or private).
2. Commit your code files to your git repository:
   - `app.py`
   - `vision_ai.py`
   - `requirements.txt`
   - **CRITICAL**: Do **NOT** push your `.env` file to GitHub, as it contains your private API Key! (Make sure `.env` is listed in your `.gitignore` file).

### Step 2: Set up Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/) and log in using your GitHub account.
2. Click the **"New app"** button.
3. Select your repository, branch, and specify the main file path: **`app.py`**.

### Step 3: Add your API Key to Streamlit Secrets

Since we don't upload the `.env` file to GitHub, we configure the API Key inside Streamlit's secure dashboard:

1. Before clicking deploy, click on **"Advanced settings..."** (or go to settings after deploying).
2. Under **Secrets**, paste your configuration in TOML format:
   ```toml
   GEMINI_API_KEY = "your_actual_api_key_here"
   GEMINI_MODEL = "gemini-2.5-flash"
   ```
3. Click **Save**.
4. Click **Deploy**. Your app will be live on a custom URL (e.g. `https://your-app.streamlit.app`) within a minute!

---

## Method 2: Hugging Face Spaces (Alternative Free Option)

Hugging Face Spaces offers free hosting for Streamlit applications.

### Step 1: Create a Space on Hugging Face

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces) and log in or register.
2. Click **Create new Space**.
3. Choose a name, select **Streamlit** as the SDK, and choose the free **CPU Basic** hardware tier.
4. Set the space visibility (Public or Private).

### Step 2: Upload Files

Clone the space repository or upload the files directly via the Hugging Face web UI:

- `app.py`
- `vision_ai.py`
- `requirements.txt`

### Step 3: Set Secrets (API Key)

1. In your Hugging Face Space page, navigate to **Settings**.
2. Scroll down to the **Variables and secrets** section.
3. Click **New secret**.
4. Set:
   - **Name**: `GEMINI_API_KEY`
   - **Value**: Your actual Gemini API Key
5. (Optional) Set another secret for the model:
   - **Name**: `GEMINI_MODEL`
   - **Value**: `gemini-2.5-flash`
6. Hugging Face will automatically restart and deploy your app.
