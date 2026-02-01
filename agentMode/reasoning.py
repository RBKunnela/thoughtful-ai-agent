"""
ARMOUR AgentMode Reasoning Engine
Veritas-Framework inspired reasoning for autonomous decision making.
"""

from dataclasses import dataclass, field
from typing import Optional, Callable
from datetime import datetime
from enum import Enum
import json

from config import config, LOGS_DIR
from knowledge import KnowledgeBase, KnowledgeItem
from memory import AlmaMemory


class ReasoningStrategy(Enum):
    """Available reasoning strategies."""
    DIRECT = "direct"           # Direct knowledge base lookup
    SEMANTIC = "semantic"       # Semantic similarity matching
    CONTEXTUAL = "contextual"   # Use conversation context
    COMPOSITIONAL = "compositional"  # Combine multiple knowledge items
    INFERENTIAL = "inferential"      # Infer from related knowledge


@dataclass
class ReasoningStep:
    """A single step in the reasoning chain."""
    step_number: int
    strategy: ReasoningStrategy
    input_data: dict
    output_data: dict
    confidence: float
    reasoning: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> dict:
        return {
            "step": self.step_number,
            "strategy": self.strategy.value,
            "input": self.input_data,
            "output": self.output_data,
            "confidence": self.confidence,
            "reasoning": self.reasoning,
            "timestamp": self.timestamp
        }


@dataclass
class ReasoningResult:
    """Result of a reasoning process."""
    query: str
    answer: str
    confidence: float
    strategy_used: ReasoningStrategy
    reasoning_chain: list[ReasoningStep]
    sources: list[int]  # Indices into knowledge base
    metadata: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "query": self.query,
            "answer": self.answer,
            "confidence": self.confidence,
            "strategy": self.strategy_used.value,
            "chain": [s.to_dict() for s in self.reasoning_chain],
            "sources": self.sources,
            "metadata": self.metadata
        }


class VeritasReasoner:
    """
    Veritas Reasoning Framework

    Provides multi-strategy reasoning for autonomous agents with:
    - Chain-of-thought reasoning
    - Multiple reasoning strategies
    - Confidence scoring
    - Explainable decisions
    - Learning from outcomes
    """

    def __init__(self, knowledge_base: KnowledgeBase, memory: AlmaMemory):
        self.kb = knowledge_base
        self.memory = memory
        self.reasoning_log: list[ReasoningResult] = []

        # TF-IDF for semantic matching
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )
        self._update_vectors()
        self.cosine_similarity = cosine_similarity

    def _update_vectors(self):
        """Update TF-IDF vectors when knowledge base changes."""
        questions = self.kb.get_questions()
        if questions:
            self.question_vectors = self.vectorizer.fit_transform(questions)
        else:
            self.question_vectors = None

    def reason(self, query: str, max_depth: int = None) -> ReasoningResult:
        """
        Main reasoning entry point.
        Attempts multiple strategies to find the best answer.
        """
        max_depth = max_depth or config.reasoning_depth
        chain: list[ReasoningStep] = []

        # Step 1: Try direct semantic matching
        step1 = self._semantic_match(query, 1)
        chain.append(step1)

        if step1.confidence >= config.confidence_threshold:
            result = self._create_result(query, step1, chain)
            self._log_reasoning(result)
            return result

        # Step 2: Try contextual reasoning with memory
        if max_depth >= 2:
            step2 = self._contextual_reason(query, step1, 2)
            chain.append(step2)

            if step2.confidence >= config.confidence_threshold:
                result = self._create_result(query, step2, chain)
                self._log_reasoning(result)
                return result

        # Step 3: Try compositional reasoning
        if max_depth >= 3:
            step3 = self._compositional_reason(query, chain, 3)
            chain.append(step3)

            if step3.confidence >= config.confidence_threshold:
                result = self._create_result(query, step3, chain)
                self._log_reasoning(result)
                return result

        # Fallback: Use best result from chain
        best_step = max(chain, key=lambda s: s.confidence)
        result = self._create_result(query, best_step, chain)
        self._log_reasoning(result)
        return result

    def _semantic_match(self, query: str, step_num: int) -> ReasoningStep:
        """Direct semantic similarity matching against knowledge base."""
        import numpy as np

        if self.question_vectors is None or not query.strip():
            return ReasoningStep(
                step_number=step_num,
                strategy=ReasoningStrategy.SEMANTIC,
                input_data={"query": query},
                output_data={"answer": None, "match_index": -1},
                confidence=0.0,
                reasoning="No knowledge base available or empty query"
            )

        # Vectorize query
        query_vector = self.vectorizer.transform([query])

        # Calculate similarities
        similarities = self.cosine_similarity(query_vector, self.question_vectors)[0]
        best_idx = int(np.argmax(similarities))
        best_score = float(similarities[best_idx])

        if best_score >= config.similarity_threshold:
            answer = self.kb.items[best_idx].answer
            self.kb.record_access(best_idx)
            reasoning = f"Found match with similarity {best_score:.2f} to: '{self.kb.items[best_idx].question}'"
        else:
            answer = None
            reasoning = f"No sufficient match found (best: {best_score:.2f})"

        return ReasoningStep(
            step_number=step_num,
            strategy=ReasoningStrategy.SEMANTIC,
            input_data={"query": query},
            output_data={"answer": answer, "match_index": best_idx, "similarity": best_score},
            confidence=best_score,
            reasoning=reasoning
        )

    def _contextual_reason(self, query: str, prev_step: ReasoningStep,
                           step_num: int) -> ReasoningStep:
        """Use conversation context to improve understanding."""
        context = self.memory.get_conversation_context(3)
        user_profile = self.memory.get_user_profile()

        # Check if query relates to previous topics
        related_topics = []
        query_lower = query.lower()

        for topic, count in user_profile.get("topics_of_interest", {}).items():
            if count > 0:
                related_topics.append(topic)

        # Expand query with context
        expanded_query = query
        if context:
            # Add context from recent conversations
            recent_topics = []
            for conv in context:
                user_msg = conv.get("user", "").lower()
                for topic in ["eva", "cam", "phil", "claims", "payment", "eligibility"]:
                    if topic in user_msg:
                        recent_topics.append(topic)

            if recent_topics and not any(t in query_lower for t in recent_topics):
                # Query might be a follow-up
                expanded_query = f"{query} {' '.join(recent_topics)}"

        # Re-run semantic match with expanded query
        if expanded_query != query:
            import numpy as np
            query_vector = self.vectorizer.transform([expanded_query])
            similarities = self.cosine_similarity(query_vector, self.question_vectors)[0]
            best_idx = int(np.argmax(similarities))
            best_score = float(similarities[best_idx])

            if best_score > prev_step.confidence:
                answer = self.kb.items[best_idx].answer
                self.kb.record_access(best_idx)
                return ReasoningStep(
                    step_number=step_num,
                    strategy=ReasoningStrategy.CONTEXTUAL,
                    input_data={"query": query, "expanded": expanded_query, "context_size": len(context)},
                    output_data={"answer": answer, "match_index": best_idx, "similarity": best_score},
                    confidence=best_score,
                    reasoning=f"Used context to expand query. New similarity: {best_score:.2f}"
                )

        return ReasoningStep(
            step_number=step_num,
            strategy=ReasoningStrategy.CONTEXTUAL,
            input_data={"query": query, "context_size": len(context)},
            output_data={"answer": prev_step.output_data.get("answer"),
                        "match_index": prev_step.output_data.get("match_index", -1)},
            confidence=prev_step.confidence,
            reasoning="Context did not improve match confidence"
        )

    def _compositional_reason(self, query: str, chain: list[ReasoningStep],
                               step_num: int) -> ReasoningStep:
        """Combine multiple knowledge items to compose an answer."""
        import numpy as np

        query_vector = self.vectorizer.transform([query])
        similarities = self.cosine_similarity(query_vector, self.question_vectors)[0]

        # Get top 3 matches
        top_indices = np.argsort(similarities)[-3:][::-1]
        top_scores = [similarities[i] for i in top_indices]

        # Only compose if we have multiple relevant matches
        if top_scores[0] < 0.2:
            return ReasoningStep(
                step_number=step_num,
                strategy=ReasoningStrategy.COMPOSITIONAL,
                input_data={"query": query},
                output_data={"answer": None, "match_indices": []},
                confidence=0.0,
                reasoning="No relevant knowledge items found for composition"
            )

        # Compose answer from top matches
        composed_parts = []
        used_indices = []

        for idx, score in zip(top_indices, top_scores):
            if score >= 0.15:  # Include if somewhat relevant
                item = self.kb.items[idx]
                composed_parts.append(f"• {item.answer}")
                used_indices.append(int(idx))
                self.kb.record_access(idx)

        if len(composed_parts) > 1:
            composed_answer = "Based on multiple relevant topics:\n\n" + "\n\n".join(composed_parts)
            avg_confidence = sum(top_scores[:len(used_indices)]) / len(used_indices)

            return ReasoningStep(
                step_number=step_num,
                strategy=ReasoningStrategy.COMPOSITIONAL,
                input_data={"query": query},
                output_data={"answer": composed_answer, "match_indices": used_indices},
                confidence=avg_confidence * 1.1,  # Slight boost for composition
                reasoning=f"Composed answer from {len(used_indices)} knowledge items"
            )

        return ReasoningStep(
            step_number=step_num,
            strategy=ReasoningStrategy.COMPOSITIONAL,
            input_data={"query": query},
            output_data={"answer": None, "match_indices": []},
            confidence=chain[-1].confidence if chain else 0.0,
            reasoning="Insufficient relevant items for meaningful composition"
        )

    def _create_result(self, query: str, best_step: ReasoningStep,
                       chain: list[ReasoningStep]) -> ReasoningResult:
        """Create final reasoning result."""
        answer = best_step.output_data.get("answer")

        if not answer:
            answer = self._get_fallback_response(query)

        sources = []
        match_idx = best_step.output_data.get("match_index", -1)
        if match_idx >= 0:
            sources.append(match_idx)
        match_indices = best_step.output_data.get("match_indices", [])
        sources.extend([i for i in match_indices if i not in sources])

        return ReasoningResult(
            query=query,
            answer=answer,
            confidence=best_step.confidence,
            strategy_used=best_step.strategy,
            reasoning_chain=chain,
            sources=sources
        )

    def _get_fallback_response(self, query: str) -> str:
        """Generate intelligent fallback response."""
        # Check for greeting patterns
        greetings = ["hello", "hi", "hey", "good morning", "good afternoon"]
        if any(g in query.lower() for g in greetings):
            return "Hello! I'm ARIA, your Thoughtful AI assistant. How can I help you learn about our healthcare automation agents today?"

        # Check for thanks patterns
        thanks = ["thank", "thanks", "appreciate"]
        if any(t in query.lower() for t in thanks):
            return "You're welcome! Is there anything else you'd like to know about our AI agents?"

        # Default fallback with context
        user_profile = self.memory.get_user_profile()
        topics = list(user_profile.get("topics_of_interest", {}).keys())

        response = (
            "I don't have specific information about that topic, but I'd love to help! "
            "I specialize in Thoughtful AI's healthcare automation agents:\n\n"
            "• **EVA** - Eligibility Verification Agent\n"
            "• **CAM** - Claims Processing Agent\n"
            "• **PHIL** - Payment Posting Agent\n\n"
        )

        if topics:
            response += f"Based on our conversation, you seem interested in {', '.join(topics[:2])}. Would you like more details?"
        else:
            response += "What would you like to learn about?"

        return response

    def _log_reasoning(self, result: ReasoningResult):
        """Log reasoning for analysis and learning."""
        self.reasoning_log.append(result)

        # Save to file periodically
        if len(self.reasoning_log) % 10 == 0:
            log_file = LOGS_DIR / f"reasoning_{datetime.now().strftime('%Y%m%d')}.json"
            existing = []
            if log_file.exists():
                try:
                    with open(log_file) as f:
                        existing = json.load(f)
                except:
                    pass

            existing.extend([r.to_dict() for r in self.reasoning_log[-10:]])
            with open(log_file, 'w') as f:
                json.dump(existing, f, indent=2)

    def learn_from_feedback(self, query: str, response: str, helpful: bool):
        """Learn from user feedback to improve future responses."""
        self.memory.remember_feedback(query, response, helpful)

        if not helpful:
            # Mark as something to learn
            relevant = self.memory.recall_relevant(query, 3)
            if relevant:
                # User didn't find answer helpful - maybe need to add knowledge
                pass  # Could trigger autonomous knowledge expansion here

    def explain_reasoning(self, result: ReasoningResult) -> str:
        """Generate human-readable explanation of reasoning process."""
        lines = [f"**Reasoning Process for:** \"{result.query}\"\n"]

        for step in result.reasoning_chain:
            lines.append(f"**Step {step.step_number}** ({step.strategy.value}):")
            lines.append(f"  {step.reasoning}")
            lines.append(f"  Confidence: {step.confidence:.1%}\n")

        lines.append(f"**Final Strategy:** {result.strategy_used.value}")
        lines.append(f"**Confidence:** {result.confidence:.1%}")

        return "\n".join(lines)
