
import numpy as np
from typing import Dict, List

class ScoringEngine:
    """Calculates evaluation scores."""
    
    @staticmethod
    def calculate_average(scores: List[int]) -> float:
        """Calculates the average score."""
        if not scores:
            return 0.0
        return float(np.mean(scores))
    
    @staticmethod
    def calculate_weighted_score(scores: Dict[str, int], weights: Dict[str, float]) -> float:
        """Calculates a weighted score based on categories."""
        total_weight = sum(weights.values())
        weighted_sum = sum(scores[cat] * weights.get(cat, 1.0) for cat in scores)
        return weighted_sum / total_weight if total_weight > 0 else 0.0
    
    @staticmethod
    def get_quality_percentage(score: float, max_score: int = 5) -> float:
        """Converts a score to a percentage."""
        return (score / max_score) * 100
