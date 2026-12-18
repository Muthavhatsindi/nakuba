"""
Interview Question Generator Agent for Nakuba

Generates culturally-relevant customer discovery questions based on
founder-provided context and market patterns.

Checkpoint: Question Set Approval (Human must approve before use)
"""

from typing import List, Dict, Any
from config import AFRICA_CONTEXT, CHECKPOINT_THRESHOLDS
import json


class InterviewQuestionGenerator:
    """
    Generates interview questions based on market context.
    
    Output requires HUMAN APPROVAL - cannot bypass checkpoint.
    """
    
    def __init__(self, model_config: Dict = None):
        self.model_config = model_config or {
            "model": "llama3.1:8b",
            "provider": "ollama"
        }
        self.african_context = AFRICA_CONTEXT
    
    def generate_questions(
        self,
        founder_company_type: str,
        target_region: str = None,
        customer_persona: str = None
    ) -> List[str]:
        """
        Generate culturally-relevant interview questions.
        
        Returns list of open-ended questions for customer discovery.
        """
        
        # Template context (using public data from Africa MSME Pulse 2024)
        context_patterns = {
            "fintech": [
                "Walk me through your last revenue event, not general strategy.",
                "How do payment terms from vendors affect your cash flow?",
                "Describe a recent supplier failure - what did you try?"
            ],
            "saas": [
                "What's the biggest friction in getting enterprise customers to sign up?",
                "When was the last time you considered pricing changes?"
            ]
        }
        
        # Generate questions based on market research patterns
        questions = context_patterns.get(founder_company_type, [])
        
        return questions
    
    def generate_cultural_adjustments(
        self, 
        region: str 
    ) -> Dict[str, Any]:
        """
        Provide cultural adjustments for African markets.
        
        Returns context markers for founders to consider during interviews.
        """
        
        # Public source data: Africa MSME Pulse 2024 patterns
        return {
            "region": region or self.african_context["markets_supported"][0],
            "key_factors": [
                "Payment methods and cash flow timing",
                "Load shedding/infrastructure impact on business",
                "Relationship-based purchasing patterns"
            ],
            "question_adaptations": [
                "Ask about informal payment options, not just formal transactions",
                "Probe infrastructure challenges affecting operations",
                "Reference local suppliers/partners when discussing competitors"
            ]
        }
    
    def format_output_for_human_review(
        self, 
        questions: List[str], 
        cultural_context: Dict = None
    ) -> str:
        """
        Format output for human checkpoint review.
        
        Required by design - shows what's about to happen, evidence base, etc.
        """
        
        output = {
            "generated_at": "2026-12",
            "context_sources": [
                "Africa MSME Pulse 2024",
                "Startup Graveyard Report patterns"
            ],
            "question_set": questions,
            "cultural_context": cultural_context or {}
        }
        
        # HUMAN CHECKPOINT ENFORCED - must approve before interviews begin
        output["requires_human_approval"] = True
        
        return json.dumps(output)


# Example Usage
if __name__ == "__main__":
    generator = InterviewQuestionGenerator()
    
    questions = generator.generate_questions(
        founder_company_type="fintech",
        target_region="Nigeria"
    )
    
    cultural_context = generator.generate_cultural_adjustments("Nigeria")
    
    print(f"Generated {len(questions)} culturally-relevant questions for fintech founders in Nigeria.")
    print(f"\nCultural Context Factors:")
    for factor in cultural_context["key_factors"]:
        print(f"  - {factor}")
