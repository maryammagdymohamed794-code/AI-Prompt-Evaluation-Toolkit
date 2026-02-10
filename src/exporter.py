
import pandas as pd
import json
import os
from fpdf import FPDF

class DataExporter:
    """Exports evaluation reports in various formats."""
    
    def to_csv(self, df: pd.DataFrame, path: str):
        df.to_csv(path, index=False)
        
    def to_excel(self, df: pd.DataFrame, path: str):
        df.to_excel(path, index=False)
        
    def to_json(self, data: dict, path: str):
        with open(path, \'w\', encoding=\'utf-8\') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
    def to_pdf(self, content: str, path: str):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, content)
        pdf.output(path)
