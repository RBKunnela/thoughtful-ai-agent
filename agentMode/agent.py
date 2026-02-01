"""
ARMOUR AgentMode - Autonomous AI Agent
Main agent class combining memory, reasoning, and learning.
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime

from config import config, AgentConfig
from knowledge import KnowledgeBase
from memory import AlmaMemory
from reasoning import VeritasReasoner, ReasoningResult


@dataclass
class AgentResponse:
    """Response from the autonomous agent."""
    message: str
    confidence: float
    reasoning_used: str
    sources_used: int
    memory_context: int
    is_fallback: bool


class ARIAAgent:
    """
    ARIA: Autonomous Reasoning & Intelligence Agent

    An autonomous AI agent that combines:
    - Alma-Memory: Persistent, contextual memory
    - Veritas-Framework: Multi-strategy reasoning
    - Dynamic learning from interactions
    """

    def __init__(self, session_id: Optional[str] = None, cfg: Optional[AgentConfig] = None):
        self.config = cfg or config
        self.name = self.config.name
        self.version = self.config.version

        # Initialize core components
        self.knowledge = KnowledgeBase()
        self.memory = AlmaMemory(session_id=session_id)
        self.reasoner = VeritasReasoner(self.knowledge, self.memory)

        # Session state
        self.conversation_count = 0
        self.session_start = datetime.now()

    def respond(self, user_message: str, chat_history: list) -> tuple[str, list]:
        """
        Process user message and generate autonomous response.

        Args:
            user_message: The user's input message
            chat_history: List of message dictionaries

        Returns:
            Tuple of (empty string for input clear, updated chat history)
        """
        if not user_message.strip():
            return "", chat_history

        # Reason about the query
        result = self.reasoner.reason(user_message)

        # Store in memory
        self.memory.remember_conversation(
            user_message,
            result.answer,
            metadata={
                "confidence": result.confidence,
                "strategy": result.strategy_used.value
            }
        )

        # Update state
        self.conversation_count += 1

        # Periodic memory consolidation
        if self.conversation_count % 5 == 0:
            self.memory.consolidate()

        # Update chat history
        chat_history.append({"role": "user", "content": user_message})
        chat_history.append({"role": "assistant", "content": result.answer})

        return "", chat_history

    def respond_with_details(self, user_message: str) -> AgentResponse:
        """Get detailed response with metadata."""
        result = self.reasoner.reason(user_message)

        self.memory.remember_conversation(
            user_message,
            result.answer,
            metadata={
                "confidence": result.confidence,
                "strategy": result.strategy_used.value
            }
        )

        self.conversation_count += 1

        return AgentResponse(
            message=result.answer,
            confidence=result.confidence,
            reasoning_used=result.strategy_used.value,
            sources_used=len(result.sources),
            memory_context=len(self.memory.get_conversation_context()),
            is_fallback=result.confidence < self.config.confidence_threshold
        )

    def provide_feedback(self, helpful: bool, query: str = "", response: str = ""):
        """Allow user to provide feedback on responses."""
        if query and response:
            self.reasoner.learn_from_feedback(query, response, helpful)

        # Get last conversation from memory
        recent = self.memory.recall_recent(1, memory_type="conversation")
        if recent:
            conv = recent[0].content
            self.reasoner.learn_from_feedback(
                conv.get("user", query),
                conv.get("agent", response),
                helpful
            )

    def get_reasoning_explanation(self, query: str) -> str:
        """Get explanation of reasoning for a query."""
        result = self.reasoner.reason(query)
        return self.reasoner.explain_reasoning(result)

    def get_stats(self) -> dict:
        """Get agent statistics."""
        memory_stats = self.memory.get_stats()

        return {
            "agent": {
                "name": self.name,
                "version": self.version,
                "session_start": self.session_start.isoformat(),
                "conversations": self.conversation_count
            },
            "memory": memory_stats,
            "knowledge": {
                "total_items": len(self.knowledge.items),
                "categories": list(set(item.category for item in self.knowledge.items))
            }
        }

    def learn_new_knowledge(self, question: str, answer: str,
                            category: str = "learned") -> bool:
        """Autonomously add new knowledge."""
        if self.config.learning_enabled:
            self.knowledge.add_knowledge(question, answer, category)
            self.reasoner._update_vectors()  # Refresh search vectors
            return True
        return False

    def reset_session(self):
        """Reset current session while preserving long-term memory."""
        self.memory.consolidate()
        self.memory.short_term = []
        self.conversation_count = 0
        self.session_start = datetime.now()
