from google import genai
from google.genai import errors as genai_errors
from google.genai import types
import PIL.Image
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List

# Load environment variables from .env if present (override ensures .env edits take effect)
load_dotenv(override=True)

DEFAULT_MODEL = "gemini-3.8-flash"
FALLBACK_MODELS = [
    "gemini-3.8-flash",
    "gemini-flash-latest",
    "gemini-3-flash-preview",
    "gemini-3.1-flash-lite",
]

class RecipeSchema(BaseModel):
    title: str = Field(description="Title of the dish with emojis")
    overview: str = Field(description="A mouth-watering description of the dish including texture, flavor profile, and context")
    prep_time: str = Field(description="Preparation time, e.g., '20 mins'")
    cook_time: str = Field(description="Cooking time, e.g., '30 mins'")
    servings: str = Field(description="Number of servings, e.g., '4 servings' or '12-16 slices'")
    difficulty: str = Field(description="Difficulty level, e.g., 'Easy', 'Medium', 'Hard', 'Advanced'")
    ingredients: List[str] = Field(description="List of ingredients, including quantities and any sub-headings (like 'For the Batter:')")
    instructions: List[str] = Field(description="Step-by-step cooking instructions (chronological steps)")
    tips: List[str] = Field(description="Chef secrets, plating tips, variations, or storage recommendations")

def get_recipe(image_path, api_key=None, model_name=DEFAULT_MODEL):
    """
    Analyzes a food image and generates a structured JSON recipe using Google GenAI SDK.
    Automatically falls back to other available Flash models if the primary model
    returns a transient 503/429 or 404 error.
    
    Args:
        image_path (str): Path to the image file.
        api_key (str, optional): Gemini API Key. If not provided, loads from environment.
        model_name (str): Gemini model name to use. Defaults to DEFAULT_MODEL.
        
    Returns:
        str: JSON representation of the recipe matching RecipeSchema.
    """
    load_dotenv(override=True)
    key_to_use = api_key or os.environ.get("GEMINI_API_KEY")
    if not key_to_use:
        raise ValueError(
            "Gemini API Key is missing. Please set GEMINI_API_KEY in your .env file."
        )
        
    client = genai.Client(api_key=key_to_use)
    
    with PIL.Image.open(image_path) as sample_file:
        # Load the image data into memory to allow closing the file descriptor immediately
        sample_file.load()
    
    prompt = (
        "You are an expert AI Chef and culinary master. Analyze the provided food image, "
        "identify the dish, and generate a beautiful, mouth-watering, and highly detailed step-by-step recipe."
    )
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=RecipeSchema,
    )

    models_to_try = list(dict.fromkeys([model_name] + FALLBACK_MODELS))
    last_error = None

    for candidate_model in models_to_try:
        try:
            response = client.models.generate_content(
                model=candidate_model,
                contents=[prompt, sample_file],
                config=config,
            )
            return response.text
        except genai_errors.APIError as e:
            # Fall back on high demand (503), rate limit (429), or retired model (404)
            if e.code in (404, 429, 503):
                last_error = e
                continue
            raise

    raise last_error




    