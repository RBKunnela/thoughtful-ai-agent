"""
ARMOUR AgentMode Memory System
Alma-Memory inspired persistent memory for autonomous agents.
"""

from dataclasses import dataclass, field
from typing import Optional, Any
from datetime import datetime, timedelta
import json
import hashlib
from pathlib import Path
from collections import defaultdict

from config import MEMORY_DIR, config


@dataclass
class MemoryItem:
    """A single memory item."""
    id: str
    type: str  # "conversation", "fact", "preference", "feedback"
    content: dict
    importance: float = 0.5
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_accessed: str = field(default_factory=lambda: datetime.now().isoformat())
    access_count: int = 0
    associations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "type": self.type,
            "content": self.content,
            "importance": self.importance,
            "created_at": self.created_at,
            "last_accessed": self.last_accessed,
            "access_count": self.access_count,
            "associations": self.associations
        }

    @classmethod
    def from_dict(cls, data: dict) -> "MemoryItem":
        return cls(**data)


class AlmaMemory:
    """
    Alma-Memory: Adaptive Long-term Memory Architecture

    Provides persistent, contextual memory for autonomous agents with:
    - Conversation history tracking
    - User preference learning
    - Fact extraction and storage
    - Memory consolidation and decay
    - Associative recall
    """

    def __init__(self, session_id: Optional[str] = None):
        self.session_id = session_id or self._generate_session_id()
        self.memory_file = MEMORY_DIR / f"memory_{self.session_id}.json"
        self.global_memory_file = MEMORY_DIR / "global_memory.json"

        self.short_term: list[MemoryItem] = []  # Current session
        self.long_term: list[MemoryItem] = []   # Persisted across sessions
        self.working: dict[str, Any] = {}       # Active context

        self._load_memories()

    def _generate_session_id(self) -> str:
        """Generate unique session ID."""
        timestamp = datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:12]

    def _load_memories(self):
        """Load memories from persistent storage."""
        # Load session memory
        if self.memory_file.exists():
            try:
                with open(self.memory_file) as f:
                    data = json.load(f)
                    self.short_term = [MemoryItem.from_dict(m) for m in data.get("short_term", [])]
            except (json.JSONDecodeError, KeyError):
                pass

        # Load global memory
        if self.global_memory_file.exists():
            try:
                with open(self.global_memory_file) as f:
                    data = json.load(f)
                    self.long_term = [MemoryItem.from_dict(m) for m in data.get("long_term", [])]
            except (json.JSONDecodeError, KeyError):
                pass

    def save(self):
        """Persist memories to storage."""
        # Save session memory
        with open(self.memory_file, 'w') as f:
            json.dump({
                "session_id": self.session_id,
                "short_term": [m.to_dict() for m in self.short_term]
            }, f, indent=2)

        # Save global memory
        with open(self.global_memory_file, 'w') as f:
            json.dump({
                "long_term": [m.to_dict() for m in self.long_term]
            }, f, indent=2)

    def remember_conversation(self, user_message: str, agent_response: str,
                               metadata: Optional[dict] = None) -> MemoryItem:
        """Store a conversation exchange."""
        memory_id = hashlib.md5(f"{user_message}{datetime.now()}".encode()).hexdigest()[:16]

        item = MemoryItem(
            id=memory_id,
            type="conversation",
            content={
                "user": user_message,
                "agent": agent_response,
                "metadata": metadata or {}
            },
            importance=self._calculate_importance(user_message, agent_response)
        )

        self.short_term.append(item)

        # Promote important memories to long-term
        if item.importance > 0.7:
            self.long_term.append(item)

        self.save()
        return item

    def remember_fact(self, fact: str, source: str = "inferred",
                      confidence: float = 0.8) -> MemoryItem:
        """Store a learned fact."""
        memory_id = hashlib.md5(fact.encode()).hexdigest()[:16]

        item = MemoryItem(
            id=memory_id,
            type="fact",
            content={
                "fact": fact,
                "source": source,
                "confidence": confidence
            },
            importance=confidence
        )

        self.long_term.append(item)
        self.save()
        return item

    def remember_preference(self, key: str, value: Any,
                            confidence: float = 0.9) -> MemoryItem:
        """Store a user preference."""
        memory_id = hashlib.md5(f"pref_{key}".encode()).hexdigest()[:16]

        # Update existing preference or create new
        existing = self.recall_preference(key)
        if existing:
            existing.content["value"] = value
            existing.content["confidence"] = confidence
            existing.last_accessed = datetime.now().isoformat()
            existing.access_count += 1
            self.save()
            return existing

        item = MemoryItem(
            id=memory_id,
            type="preference",
            content={
                "key": key,
                "value": value,
                "confidence": confidence
            },
            importance=0.8
        )

        self.long_term.append(item)
        self.save()
        return item

    def remember_feedback(self, query: str, response: str,
                          helpful: bool, details: str = "") -> MemoryItem:
        """Store user feedback for learning."""
        memory_id = hashlib.md5(f"{query}{response}{datetime.now()}".encode()).hexdigest()[:16]

        item = MemoryItem(
            id=memory_id,
            type="feedback",
            content={
                "query": query,
                "response": response,
                "helpful": helpful,
                "details": details
            },
            importance=0.9 if not helpful else 0.6  # Negative feedback is more important to learn from
        )

        self.long_term.append(item)
        self.save()
        return item

    def recall_recent(self, n: int = 5, memory_type: Optional[str] = None) -> list[MemoryItem]:
        """Recall recent memories from short-term storage."""
        memories = self.short_term
        if memory_type:
            memories = [m for m in memories if m.type == memory_type]
        return sorted(memories, key=lambda m: m.created_at, reverse=True)[:n]

    def recall_relevant(self, query: str, n: int = 5) -> list[MemoryItem]:
        """Recall memories relevant to a query using keyword matching."""
        query_words = set(query.lower().split())

        scored_memories = []
        for memory in self.short_term + self.long_term:
            content_str = json.dumps(memory.content).lower()
            content_words = set(content_str.split())
            overlap = len(query_words & content_words)
            if overlap > 0:
                score = overlap * memory.importance
                scored_memories.append((score, memory))

        scored_memories.sort(key=lambda x: x[0], reverse=True)
        return [m for _, m in scored_memories[:n]]

    def recall_preference(self, key: str) -> Optional[MemoryItem]:
        """Recall a specific preference."""
        for memory in self.long_term:
            if memory.type == "preference" and memory.content.get("key") == key:
                memory.last_accessed = datetime.now().isoformat()
                memory.access_count += 1
                return memory
        return None

    def get_conversation_context(self, n: int = 3) -> list[dict]:
        """Get recent conversation context for reasoning."""
        recent = self.recall_recent(n, memory_type="conversation")
        return [m.content for m in recent]

    def get_user_profile(self) -> dict:
        """Build user profile from preferences and patterns."""
        profile = {
            "preferences": {},
            "topics_of_interest": defaultdict(int),
            "feedback_summary": {"positive": 0, "negative": 0}
        }

        for memory in self.long_term:
            if memory.type == "preference":
                profile["preferences"][memory.content["key"]] = memory.content["value"]
            elif memory.type == "conversation":
                # Extract topics
                user_msg = memory.content.get("user", "").lower()
                for topic in ["eva", "cam", "phil", "claims", "payment", "eligibility"]:
                    if topic in user_msg:
                        profile["topics_of_interest"][topic] += 1
            elif memory.type == "feedback":
                if memory.content.get("helpful"):
                    profile["feedback_summary"]["positive"] += 1
                else:
                    profile["feedback_summary"]["negative"] += 1

        return profile

    def consolidate(self):
        """Consolidate memories - move important short-term to long-term, decay old."""
        # Move important short-term memories to long-term
        for memory in self.short_term:
            if memory.importance > 0.7 and memory not in self.long_term:
                self.long_term.append(memory)

        # Decay old memories
        cutoff = datetime.now() - timedelta(days=config.memory_decay_days)
        self.long_term = [
            m for m in self.long_term
            if datetime.fromisoformat(m.created_at) > cutoff or m.importance > 0.9
        ]

        # Limit total memories
        if len(self.long_term) > config.max_memory_items:
            # Keep most important
            self.long_term.sort(key=lambda m: m.importance, reverse=True)
            self.long_term = self.long_term[:config.max_memory_items]

        self.save()

    def _calculate_importance(self, user_message: str, agent_response: str) -> float:
        """Calculate importance score for a conversation."""
        importance = 0.5

        # Questions are more important
        if "?" in user_message:
            importance += 0.1

        # Longer exchanges are more important
        if len(agent_response) > 200:
            importance += 0.1

        # Specific topics boost importance
        important_topics = ["pricing", "demo", "integration", "security", "hipaa"]
        for topic in important_topics:
            if topic in user_message.lower():
                importance += 0.15
                break

        return min(1.0, importance)

    def get_stats(self) -> dict:
        """Get memory statistics."""
        return {
            "session_id": self.session_id,
            "short_term_count": len(self.short_term),
            "long_term_count": len(self.long_term),
            "conversation_count": len([m for m in self.short_term if m.type == "conversation"]),
            "facts_count": len([m for m in self.long_term if m.type == "fact"]),
            "preferences_count": len([m for m in self.long_term if m.type == "preference"]),
            "feedback_count": len([m for m in self.long_term if m.type == "feedback"])
        }
