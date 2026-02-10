
import pandas as pd
from datetime import datetime

class ReportGenerator:
    """Orchestrates report creation."""
    
    def __init__(self, exporter):
        self.exporter = exporter
        
    def generate_summary_text(self, evaluation_data: dict) -> str:
        summary = f"AI Prompt Evaluation Summary\n"
        summary += f"Generated on: {datetime.now().strftime(\'%Y-%m-%d %H:%M:%S\')}\n"
        summary += "="*30 + "\n"
        for key, value in evaluation_data.items():
            summary += f"{key}: {value}\n"
        return summary
