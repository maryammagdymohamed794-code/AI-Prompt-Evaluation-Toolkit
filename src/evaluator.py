
from typing import Dict, List
from src.scoring import ScoringEngine

class ResponseEvaluator:
    """Core logic for evaluating AI responses."""
    
    def __init__(self):
        self.scoring_engine = ScoringEngine()
        
    def evaluate(self, response_text: str, scores: Dict[str, int]) -> Dict:
        """Processes scores and generates a summary for a single response."""
        avg_score = self.scoring_engine.calculate_average(list(scores.values()))
        quality_pct = self.scoring_engine.get_quality_percentage(avg_score)
        
        return {
            "response_preview": response_text[:50] + "...",
            "average_score": avg_score,
            "quality_percentage": quality_pct,
            "status": "High Quality" if quality_pct > 80 else "Needs Improvement"
        }
