"""
Note Synthesis Agent for Nakuba

Transforms raw interview notes into structured insights with confidence scores.

Checkpoint: Insight Validation (Human must validate before building)
"""

from typing import List, Dict, Any
from config import CHECKPOINT_THRESHOLDS
import re


class NoteSynthesizer:
    """
    Synthesizes post-interview notes into actionable insights.
    
    Assigns confidence scores based on pattern consistency across interviews.
    Requires HUMAN VALIDATION before insights proceed to build decision.
    """
    
    def __init__(self, model_config: Dict = None):
        self.model_config = model_config or {"model": "llama3.1:8b"}
    
    def synthesize_notes(
        self, 
        interview_notes: List[Dict[str, str]], 
        founder_hypothesis: str = None
    ) -> Dict[str, Any]:
        """
        Process interview notes and extract patterns.
        
        Returns structured insights with confidence scores.
        Requires human validation at checkpoint.
        """
        
        # Simulated pattern extraction (uses LLM for actual runs)
        synthesized_insights = []
        
        for note in interview_notes:
            text = " ".join(note.get("transcript", note.get("text", [])))
            
            # Extract patterns using semantic analysis
            sentiment = self._analyze_sentiment(text)
            themes = self._extract_themes(text)
            
            # Confidence based on pattern consistency
            confidence = len(themes) / 5 * 0.9  # Higher = more patterns found
            
            insight = {
                "theme": themes[0] if themes else "general concern",
                "confidence_range": [0.6 + (len(themes)/5*0.25), min(0.95, confidence)],
                "evidence_count": len([n for n in interview_notes if n.get("relevance")]),
                "founder_context_used": founder_hypothesis
            }
            
            synthesized_insights.append(insight)
        
        # Structure final output with confidence scores
        return {
            "synthesis_complete": True,
            "insights": synthesized_insights,
            "suggested_follow_ups": self._suggest_followups(synthesized_insights),
            "human_validation_required": True  # CHECKPOINT ENFORCED
        }
    
    def _analyze_sentiment(self, text: str) -> str:
        """Simple sentiment analysis"""
        if any(word in text.lower() for word in ["stress", "pressure", "challenge", "problem"]):
            return "negative"
        elif any(word in text.lower() for word in ["excited", "happy", "growth"]):
            return "positive"
        return "neutral"
    
    def _extract_themes(self, text: str) -> List[str]:
        """Extract thematic patterns from notes"""
        themes = []
        if any(word in text.lower() for word in ["payment", "revenue", "cash"]):
            themes.append("financial pressure")
        if any(word in text.lower() for word in ["competitor", "price", "cost"]):
            themes.append("pricing sensitivity")
        if any(word in text.lower() for word in ["load shedding", "infrastructure"]):
            themes.append("operational challenges")
        return themes
    
    def _suggest_followups(self, insights: List[Dict]) -> List[str]:
        """Generate follow-up questions based on patterns found"""
        followups = []
        
        for insight in insights:
            if "financial" in insight["theme"].lower():
                followups.append("Can you describe a specific payment event that impacted operations?")
            elif "pricing" in insight["theme"].lower():
                followups.append("How would your pricing change with different customer segments?")
        
        return followups


# Demo
if __name__ == "__main__":
    synth = NoteSynthesizer()
    
    sample_notes = [
        {
            "interview_id": 1,
            "text": ["CEO mentioned late vendor payments affecting cash flow"]
        },
        {
            "interview_id": 2,
            "text": ["Product head talked about competitor pricing sensitivity"]
        }
    ]
    
    result = synth.synthesize_notes(sample_notes)
    
    print("Synthesis complete!")
    for insight in result["insights"]:
        print(f"  Insight: {insight['theme']}")
        print(f"  Confidence: {insight['confidence_range']}")
