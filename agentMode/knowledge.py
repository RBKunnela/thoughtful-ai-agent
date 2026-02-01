"""
ARMOUR AgentMode Knowledge Base
Enhanced knowledge base with dynamic learning capabilities.
"""

from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime
import json
from pathlib import Path

from config import DATA_DIR


@dataclass
class KnowledgeItem:
    """A single knowledge item with metadata."""
    question: str
    answer: str
    category: str = "general"
    tags: list[str] = field(default_factory=list)
    confidence: float = 1.0
    source: str = "predefined"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    access_count: int = 0
    helpful_count: int = 0

    def to_dict(self) -> dict:
        return {
            "question": self.question,
            "answer": self.answer,
            "category": self.category,
            "tags": self.tags,
            "confidence": self.confidence,
            "source": self.source,
            "created_at": self.created_at,
            "access_count": self.access_count,
            "helpful_count": self.helpful_count
        }

    @classmethod
    def from_dict(cls, data: dict) -> "KnowledgeItem":
        return cls(**data)


class KnowledgeBase:
    """Dynamic knowledge base with learning capabilities."""

    def __init__(self, file_path: Optional[Path] = None):
        self.file_path = file_path or (DATA_DIR / "knowledge.json")
        self.items: list[KnowledgeItem] = []
        self._load_predefined()
        self._load_learned()

    def _load_predefined(self):
        """Load predefined knowledge about Thoughtful AI."""
        predefined = [
            KnowledgeItem(
                question="What does the eligibility verification agent (EVA) do?",
                answer="EVA automates the process of verifying a patient's eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections. EVA integrates with major insurance providers and can process thousands of verifications per hour.",
                category="agents",
                tags=["eva", "eligibility", "verification", "automation"]
            ),
            KnowledgeItem(
                question="What does the claims processing agent (CAM) do?",
                answer="CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements. CAM uses intelligent validation to catch errors before submission and tracks claim status in real-time.",
                category="agents",
                tags=["cam", "claims", "processing", "reimbursement"]
            ),
            KnowledgeItem(
                question="How does the payment posting agent (PHIL) work?",
                answer="PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden. PHIL handles ERA/EOB processing, identifies underpayments, and flags discrepancies for review.",
                category="agents",
                tags=["phil", "payment", "posting", "reconciliation"]
            ),
            KnowledgeItem(
                question="Tell me about Thoughtful AI's agents",
                answer="Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare revenue cycle processes. Our core agents include:\n\n• **EVA** - Eligibility Verification Agent\n• **CAM** - Claims Processing Agent  \n• **PHIL** - Payment Posting Agent\n\nEach agent is designed to integrate seamlessly with existing healthcare systems and can operate autonomously or with human oversight.",
                category="overview",
                tags=["agents", "overview", "healthcare", "automation"]
            ),
            KnowledgeItem(
                question="What are the benefits of using Thoughtful AI's agents?",
                answer="Using Thoughtful AI's agents provides significant benefits:\n\n• **Cost Reduction** - Up to 80% reduction in administrative costs\n• **Efficiency** - Process claims 10x faster than manual methods\n• **Accuracy** - 99.5% accuracy rate reduces costly errors\n• **Scalability** - Handle volume spikes without additional staff\n• **Compliance** - Built-in HIPAA compliance and audit trails\n• **Integration** - Works with major EHR/PM systems",
                category="benefits",
                tags=["benefits", "roi", "efficiency", "cost"]
            ),
            KnowledgeItem(
                question="How do I get started with Thoughtful AI?",
                answer="Getting started with Thoughtful AI is simple:\n\n1. **Schedule a Demo** - See our agents in action with your own data\n2. **Integration Assessment** - We analyze your current systems\n3. **Pilot Program** - Start with one agent on a subset of workflows\n4. **Full Deployment** - Scale across your organization\n\nMost customers see ROI within the first 30 days!",
                category="getting_started",
                tags=["onboarding", "demo", "implementation"]
            ),
            KnowledgeItem(
                question="Is Thoughtful AI HIPAA compliant?",
                answer="Yes, Thoughtful AI is fully HIPAA compliant. We maintain:\n\n• SOC 2 Type II certification\n• HIPAA Business Associate Agreements (BAA)\n• End-to-end encryption for all data\n• Comprehensive audit logging\n• Regular third-party security assessments\n\nYour patient data security is our top priority.",
                category="security",
                tags=["hipaa", "compliance", "security", "soc2"]
            ),
            KnowledgeItem(
                question="What systems does Thoughtful AI integrate with?",
                answer="Thoughtful AI integrates with major healthcare systems including:\n\n• **EHR Systems** - Epic, Cerner, Allscripts, eClinicalWorks\n• **PM Systems** - Athenahealth, NextGen, AdvancedMD\n• **Clearinghouses** - Change Healthcare, Availity, Trizetto\n• **Payers** - Direct connections to major insurance carriers\n\nWe also offer API access for custom integrations.",
                category="integrations",
                tags=["ehr", "integrations", "epic", "cerner"]
            )
        ]
        self.items.extend(predefined)

    def _load_learned(self):
        """Load previously learned knowledge from file."""
        if self.file_path.exists():
            try:
                with open(self.file_path) as f:
                    data = json.load(f)
                    for item_data in data.get("learned", []):
                        self.items.append(KnowledgeItem.from_dict(item_data))
            except (json.JSONDecodeError, KeyError):
                pass

    def save(self):
        """Save learned knowledge to file."""
        learned = [item.to_dict() for item in self.items if item.source != "predefined"]
        with open(self.file_path, 'w') as f:
            json.dump({"learned": learned}, f, indent=2)

    def add_knowledge(self, question: str, answer: str, category: str = "learned",
                      tags: list[str] = None, confidence: float = 0.8) -> KnowledgeItem:
        """Add new knowledge item (autonomous learning)."""
        item = KnowledgeItem(
            question=question,
            answer=answer,
            category=category,
            tags=tags or [],
            confidence=confidence,
            source="learned"
        )
        self.items.append(item)
        self.save()
        return item

    def get_questions(self) -> list[str]:
        """Get all questions."""
        return [item.question for item in self.items]

    def get_answers(self) -> list[str]:
        """Get all answers."""
        return [item.answer for item in self.items]

    def get_by_category(self, category: str) -> list[KnowledgeItem]:
        """Get items by category."""
        return [item for item in self.items if item.category == category]

    def get_by_tag(self, tag: str) -> list[KnowledgeItem]:
        """Get items by tag."""
        return [item for item in self.items if tag.lower() in [t.lower() for t in item.tags]]

    def record_access(self, index: int):
        """Record that a knowledge item was accessed."""
        if 0 <= index < len(self.items):
            self.items[index].access_count += 1

    def record_feedback(self, index: int, helpful: bool):
        """Record user feedback on an answer."""
        if 0 <= index < len(self.items):
            if helpful:
                self.items[index].helpful_count += 1
                self.items[index].confidence = min(1.0, self.items[index].confidence + 0.05)
            else:
                self.items[index].confidence = max(0.1, self.items[index].confidence - 0.1)
            self.save()
