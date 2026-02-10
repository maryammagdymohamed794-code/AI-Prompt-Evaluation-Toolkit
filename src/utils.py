
import os
import logging

def ensure_dir(directory: str):
    """Ensures a directory exists."""
    if not os.path.exists(directory):
        os.makedirs(directory)
        logging.info(f"Created directory: {directory}")

def format_percentage(value: float) -> str:
    """Formats a float as a percentage string."""
    return f"{value:.2f}%"
