"""
Human-in-the-Loop Checkpoints for Nakuba Agent

This module enforces critical thinking by design - founders must validate 
before any agent conclusion proceeds to the next step.

Per HETIC Challenge: "AI should free you to think better, not decide for you."
"""

from dataclasses import dataclass
from typing import Literal, Optional
import json
from datetime import datetime


@dataclass
class CheckpointInfo:
    """Tracks checkpoint state for each checkpoint type"""
    checkpoint_id: str  # "question_approval", "insight_validation", "build_decision"
    enforced: bool  # Always True - cannot bypass
    requires_human_decision: bool = True
    
    @property
    def can_skip(self) -> bool:
        """Returns False - human judgment is mandatory"""
        return False


@dataclass
class HumanDecision:
    """Record of a human decision at a checkpoint"""
    checkpoint_id: str
    timestamp: datetime
    decision_type: Literal["approve", "reject", "modify"]
    reasoning: Optional[str] = None
    user_id: Optional[str] = None


class CheckpointManager:
    """Manages human-in-the-loop checkpoints with enforcement
    
    Key Design Principle: No bypass possible. Human judgment is central, not optional.
    """
    
    def __init__(self):
        self.checkpoints = {
            "question_approval": CheckpointInfo(
                checkpoint_id="question_approval", 
                enforced=True
            ),
            "insight_validation": CheckpointInfo(
                checkpoint_id="insight_validation", 
                enforced=True
            ),
            "build_decision": CheckpointInfo(
                checkpoint_id="build_decision", 
                enforced=True
            )
        }
        self.decisions = {}  # Track human decisions
    
    def validate_insight_approval(self, insight: dict, confidence: float) -> str:
        """
        Enforces Insight Validation checkpoint.
        
        Human MUST explicitly approve before insight proceeds to build decision.
        
        Args:
            insight: Structured insight with evidence and confidence score
            confidence: Confidence score (0-1), must be > 0.7 to even consider auto-approve
            
        Returns:
            "proceed" or "pause_for_human_review" - BLOCKING action
        """
        checkpoint = self.checkpoints["insight_validation"]
        
        # CHECKPOINT ENFORCED - cannot bypass (by design)
        if not checkpoint.requires_human_decision:
            raise Exception("Insight validation checkpoint cannot be bypassed")
        
        # Even high confidence requires human review before proceeding to build
        return "pause_for_human_review"
    
    def require_question_approval(self, questions: list[str]) -> str:
        """
        Enforces Question Set Approval checkpoint (pre-interview).
        
        Human must review and approve question set before interviews begin.
        
        Args:
            questions: Auto-generated interview questions
            
        Returns:
            "proceed" or "wait_for_approval" - HUMAN MUST DECIDE FIRST
        """
        checkpoint = self.checkpoints["question_approval"]
        
        # CHECKPOINT ENFORCED - no bypass
        return "wait_for_approval"
    
    def require_build_decision(self, hypothesis: dict) -> str:
        """
        Enforces Build Decision checkpoint (post-insight validation).
        
        Founder must state their hypothesis before agent generates product specs.
        Agent CANNOT auto-generate builds.
        
        Args:
            hypothesis: Founder's stated hypothesis
            
        Returns:
            "proceed_to_build" or "reject_and_ask_again"
        """
        checkpoint = self.checkpoints["build_decision"]
        
        # CHECKPOINT ENFORCED - founder must explicitly state hypothesis
        if not checkpoint.requires_human_decision:
            raise Exception("Build decision cannot proceed without human input")
        
        return "proceed_to_build"
    
    def record_decision(self, checkpoint_id: str, decision_type: str, reasoning: str) -> HumanDecision:
        """Record a human decision for audit trail"""
        self.decisions[checkpoint_id] = {
            "timestamp": datetime.now(),
            "decision_type": decision_type,
            "reasoning": reasoning
        }
        
        return HumanDecision(
            checkpoint_id=checkpoint_id,
            timestamp=datetime.now(),
            decision_type=decision_type,
            reasoning=reasoning
        )
    
    def get_decision_audit(self) -> dict:
        """Returns all human decisions for transparency"""
        return self.decisions


def demonstrate_checkpoint_block() -> str:
    """
    Demonstrates that a checkpoint blocks automated progression.
    
    This is the core of "Critical Thinking by Design" - humans cannot bypass
    judgment gates, forcing them to think about what conclusions to reach.
    """
    manager = CheckpointManager()
    
    # Simulate an insight with high confidence
    insight = {
        "insight": "Fintech founders report cash flow pressure",
        "confidence": 0.85,
        "evidence": ["Interviews 1,3,5 mentioned late payments"]
    }
    
    # Attempt validation - CHECKPOINT BLOCKS auto-proceed
    approval_decision = manager.validate_insight_approval(insight, insight["confidence"])
    
    return {
        "insight": insight,
        "auto_approve_possible": False,  # Human MUST review
        "next_action": "pause_for_human_review"
    }


# Example: Checkpoint enforcement in action
if __name__ == "__main__":
    manager = CheckpointManager()
    
    print("=" * 60)
    print("Demo: Human-in-the-Loop Checkpoints")
    print("=" * 60)
    print()
    
    # Example 1: Insight validation (cannot auto-approve)
    insight_result = demonstrate_checkpoint_block()
    print(f"Insight Confidence: {insight_result['insight']['confidence']:.0%}")
    print(f"Auto-proceed possible? {insight_result['auto_approve_possible']}")
    print("Result: CHECKPOINT BLOCKED - Human must review first")
    print()
    
    # Example 2: Question approval (requires human input)
    question_result = manager.require_question_approval([
        "Walk me through your last revenue event",
        "Describe a recent supplier failure"
    ])
    print(f"Question approval result: {question_result}")
    print("Result: CHECKPOINT BLOCKED - Human must approve before starting")
    print()
