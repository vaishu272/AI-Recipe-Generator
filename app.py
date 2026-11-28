import streamlit as st
from PIL import Image
import os
import tempfile
from vision_ai import get_recipe

# Set Streamlit Page Configuration
st.set_page_config(
    page_title="Smart AI Chef - Recipe Generator",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium styling using CSS injection
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    font-family: 'Outfit', sans-serif !important;
}

/* Header style styling */
.chef-title {
    font-family: 'Outfit', sans-serif;
    font-weight: 800;
    font-size: 2.8rem;
    background: linear-gradient(135deg, #ff6b6b 0%, #ff8e53 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
}

.chef-subtitle {
    font-size: 1.1rem;
    color: #8a8d98;
    margin-bottom: 2rem;
}

/* Recipe container output styling */
.recipe-container {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    margin-top: 10px;
    color: #e2e8f0;
}

/* Button style overrides */
.stButton > button {
    background: linear-gradient(135deg, #ff6b6b 0%, #ff8e53 100%) !important;
    color: white !important;
    border: none !important;
    padding: 12px 30px !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    letter-spacing: 0.5px !important;
    transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important;
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(255, 107, 107, 0.5) !important;
}
.stButton > button:active {
    transform: translateY(1px) !important;
}

/* Custom styled card for uploaded image container */
.image-card {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 16px;
    padding: 15px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if "recipe" not in st.session_state:
    st.session_state.recipe = None
if "image_uploaded" not in st.session_state:
    st.session_state.image_uploaded = False
if "last_uploaded_file_name" not in st.session_state:
    st.session_state.last_uploaded_file_name = None

# Load configuration from environment variables
api_key = os.environ.get("GEMINI_API_KEY", "")
# Default model can be customized inside the .env file or default to gemini-3.8-flash
selected_model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

# Sidebar - Info only (no configuration input)
st.sidebar.markdown("## 🧑‍🍳 Smart AI Chef")
st.sidebar.markdown(
    "This smart kitchen assistant analyzes any food image and creates custom step-by-step recipes."
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    f"**Active Model:** `{selected_model}`\n\n"
    "Configure model and API key parameters directly inside your `.env` file in the project directory."
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    "### 📖 How to use:\n"
    "1. Put your API key in the `.env` file under the name `GEMINI_API_KEY`.\n"
    "2. Upload an image of any food dish in the upload section.\n"
    "3. Click **Generate Recipe** to run the AI Chef."
)

# App Content Layout
col1, col2 = st.columns([1, 1.2], gap="large")

with col1:
    st.markdown("<div class='chef-title'>🍳 Smart AI Chef</div>", unsafe_allow_html=True)
    st.markdown("<div class='chef-subtitle'>Upload a photo of any food item to generate its recipe instantly.</div>", unsafe_allow_html=True)
    
    # Image Uploader
    uploaded_file = st.file_uploader(
        "Upload Food Photo", 
        type=["jpg", "jpeg", "png", "webp"],
        help="Upload an image of a cooked dish or ingredients."
    )
    
    if uploaded_file is not None:
        st.session_state.image_uploaded = True
        
        # Reset the recipe if a new file is uploaded or changed
        if st.session_state.last_uploaded_file_name != uploaded_file.name:
            st.session_state.recipe = None
            st.session_state.last_uploaded_file_name = uploaded_file.name
            
        image = Image.open(uploaded_file)
        st.markdown("<div class='image-card'>", unsafe_allow_html=True)
        st.image(image, caption="Uploaded Food Item", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.session_state.image_uploaded = False
        st.session_state.recipe = None
        st.session_state.last_uploaded_file_name = None
        st.info("Please upload an image to begin.")

with col2:
    st.markdown("### 📋 Cooking Recipe")
    
    # Enable get recipe button only when image is uploaded
    button_disabled = not st.session_state.image_uploaded
    
    if st.button("Generate Recipe", disabled=button_disabled):
        if not api_key:
            st.error("🔑 API Key is missing. Please set your `GEMINI_API_KEY` in the `.env` file in the project folder.")
        else:
            with st.spinner("🧑‍🍳 The chef is inspecting the dish and writing down the recipe..."):
                # Save file to a temporary location securely
                suffix = os.path.splitext(uploaded_file.name)[1]
                with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
                    temp_file.write(uploaded_file.getbuffer())
                    temp_path = temp_file.name
                
                try:
                    # Request recipe from model
                    recipe_text = get_recipe(
                        temp_path, 
                        api_key=api_key,
                        model_name=selected_model
                    )
                    st.session_state.recipe = recipe_text
                except Exception as e:
                    st.error(f"❌ Error generating recipe: {e}")
                finally:
                    # Clean up the temp file
                    if os.path.exists(temp_path):
                        os.remove(temp_path)

    # Render persistent recipe if available
    if st.session_state.recipe:
        import json
        
        try:
            # Attempt to parse structured JSON
            recipe_data = json.loads(st.session_state.recipe)
            
            # Render Title
            st.markdown(f"## {recipe_data.get('title', 'Chef\'s Recommendation')}")
            
            # Render Overview
            st.markdown(f"*{recipe_data.get('overview', '')}*")
            st.markdown("---")
            
            # Render Quick Stats in 4 Columns
            s_col1, s_col2, s_col3, s_col4 = st.columns(4)
            with s_col1:
                st.markdown(f"⏱️ **Prep Time**\n\n`{recipe_data.get('prep_time', 'N/A')}`")
            with s_col2:
                st.markdown(f"🔥 **Cook Time**\n\n`{recipe_data.get('cook_time', 'N/A')}`")
            with s_col3:
                st.markdown(f"🍽️ **Servings**\n\n`{recipe_data.get('servings', 'N/A')}`")
            with s_col4:
                st.markdown(f"⭐ **Difficulty**\n\n`{recipe_data.get('difficulty', 'N/A')}`")
                
            st.markdown("---")
            
            # Render Tabs
            t_ing, t_inst, t_tips = st.tabs([
                "🛒 Ingredients", 
                "👩‍🍳 Instructions", 
                "💡 Chef's Secrets"
            ])
            
            with t_ing:
                st.markdown("##### Check off ingredients as you prepare:")
                ingredients = recipe_data.get("ingredients", [])
                for i, ing in enumerate(ingredients):
                    st.checkbox(ing, key=f"ing_check_{i}")
                    
            with t_inst:
                st.markdown("##### Chronological Cooking Steps:")
                instructions = recipe_data.get("instructions", [])
                for i, step in enumerate(instructions):
                    st.markdown(f"""
                    <div style='margin-bottom: 12px; padding: 14px; background: rgba(255,255,255,0.02); border-left: 4px solid #ff6b6b; border-radius: 8px;'>
                        <strong>Step {i+1}:</strong> {step}
                    </div>
                    """, unsafe_allow_html=True)
                    
            with t_tips:
                st.markdown("##### Pro-Tips & Variations:")
                tips = recipe_data.get("tips", [])
                for i, tip in enumerate(tips):
                    st.markdown(f"""
                    <div style='margin-bottom: 10px; padding: 12px; background: rgba(255,255,255,0.02); border-left: 4px solid #feb47b; border-radius: 8px;'>
                        💡 {tip}
                    </div>
                    """, unsafe_allow_html=True)
                    
        except Exception as e:
            # Fallback to standard markdown rendering if JSON is not valid
            st.markdown(
                f"<div class='recipe-container'>\n\n{st.session_state.recipe}\n\n</div>", 
                unsafe_allow_html=True
            )

