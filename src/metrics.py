
import pandas as pd

class MetricsCalculator:
    """Calculates aggregate metrics for the dashboard."""
    
    def __init__(self, evaluations_df: pd.DataFrame):
        self.df = evaluations_df
        
    def total_evaluations(self) -> int:
        return len(self.df)
    
    def average_overall_score(self) -> float:
        if "overall_score" in self.df.columns:
            return self.df["overall_score"].mean()
        return 0.0
    
    def best_performing_model(self) -> str:
        if "model" in self.df.columns and "overall_score" in self.df.columns:
            return self.df.groupby("model")["overall_score"].mean().idxmax()
        return "N/A"
    
    def lowest_performing_model(self) -> str:
        if "model" in self.df.columns and "overall_score" in self.df.columns:
            return self.df.groupby("model")["overall_score"].mean().idxmin()
        return "N/A"
