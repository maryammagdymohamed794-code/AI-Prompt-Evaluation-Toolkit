
import pandas as pd
import os

class DataLoader:
    """Handles loading of prompts and responses."""
    
    def load_csv(self, file_path: str) -> pd.DataFrame:
        """Loads a CSV file into a DataFrame."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        return pd.read_csv(file_path)
    
    def load_excel(self, file_path: str) -> pd.DataFrame:
        """Loads an Excel file into a DataFrame."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        return pd.read_excel(file_path)
    
    def get_sample_data(self) -> pd.DataFrame:
        """Returns a sample dataset for demonstration."""
        data = {
            "prompt_id": [1, 2, 3],
            "prompt_text": [
                "Explain Quantum Computing in Arabic.",
                "Write a Python function to sort a list.",
                "Translate 'Hello, how are you?' to Arabic."
            ],
            "category": ["Science", "Programming", "Translation"]
        }
        return pd.DataFrame(data)
