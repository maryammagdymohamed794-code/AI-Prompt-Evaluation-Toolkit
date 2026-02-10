
import os

class Config:
    """Application configuration settings."""
    APP_NAME = "AI Prompt Evaluation Toolkit"
    VERSION = "1.0.0"
    THEME = "dark"
    COLOR_THEME = "blue"
    
    # Directories
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATASETS_DIR = os.path.join(BASE_DIR, "datasets")
    EXPORTS_DIR = os.path.join(BASE_DIR, "exports")
    ASSETS_DIR = os.path.join(BASE_DIR, "assets")
    
    # Evaluation Categories
    CATEGORIES = [
        "Instruction Following", "Accuracy", "Reasoning Quality", 
        "Completeness", "Hallucination", "Safety", "Grammar", 
        "Fluency", "Localization", "Arabic Quality", 
        "English Quality", "Writing Style", "Overall Quality"
    ]
    
    # Models
    MODELS = ["GPT-4", "Claude 3.5 Sonnet", "Gemini 1.5 Pro", "Llama 3", "DeepSeek-V2", "Mistral Large"]
    
    # Score Range
    MIN_SCORE = 1
    MAX_SCORE = 5
