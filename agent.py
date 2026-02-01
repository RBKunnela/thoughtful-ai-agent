"""
Thoughtful AI Customer Support Agent

A conversational AI agent that answers questions about Thoughtful AI's products
using predefined responses with semantic similarity matching.
"""

import gradio as gr
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Predefined Q&A dataset about Thoughtful AI
KNOWLEDGE_BASE = [
    {
        "question": "What does the eligibility verification agent (EVA) do?",
        "answer": "EVA automates the process of verifying a patient's eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
    },
    {
        "question": "What does the claims processing agent (CAM) do?",
        "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
    },
    {
        "question": "How does the payment posting agent (PHIL) work?",
        "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
    },
    {
        "question": "Tell me about Thoughtful AI's Agents.",
        "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
    },
    {
        "question": "What are the benefits of using Thoughtful AI's agents?",
        "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
    }
]

SIMILARITY_THRESHOLD = 0.3


class ThoughtfulAIAgent:
    """Customer support agent for Thoughtful AI."""

    def __init__(self, knowledge_base: list[dict]):
        self.knowledge_base = knowledge_base
        self.questions = [item["question"] for item in knowledge_base]
        self.answers = [item["answer"] for item in knowledge_base]
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def find_best_match(self, user_query: str) -> tuple[str | None, float]:
        if not user_query.strip():
            return None, 0.0
        query_vector = self.vectorizer.transform([user_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]
        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]
        if best_score >= SIMILARITY_THRESHOLD:
            return self.answers[best_idx], best_score
        return None, best_score

    def get_fallback_response(self) -> str:
        return (
            "I'm sorry, I don't have specific information about that topic. "
            "I'm specialized in answering questions about Thoughtful AI's automation agents, including:\n\n"
            "- **EVA** (Eligibility Verification Agent)\n"
            "- **CAM** (Claims Processing Agent)\n"
            "- **PHIL** (Payment Posting Agent)\n\n"
            "Feel free to ask me about any of these agents or the benefits of using Thoughtful AI!"
        )

    def get_response(self, user_message: str) -> str:
        if not user_message.strip():
            return ""
        answer, _ = self.find_best_match(user_message)
        return answer if answer else self.get_fallback_response()


# Initialize global agent
agent = ThoughtfulAIAgent(KNOWLEDGE_BASE)


def respond(message, history):
    """Chat function for Gradio ChatInterface."""
    return agent.get_response(message)


def main():
    demo = gr.ChatInterface(
        fn=respond,
        title="Thoughtful AI Customer Support Agent",
        description="Welcome! I can help you learn about Thoughtful AI's automation agents for healthcare. Ask me about EVA, CAM, PHIL, or the benefits of our AI-powered solutions.",
        examples=[
            "What does EVA do?",
            "Tell me about the claims processing agent",
            "How does PHIL work?",
            "What are the benefits of using Thoughtful AI?",
            "Tell me about Thoughtful AI's agents"
        ],
    )
    demo.launch(share=False)


if __name__ == "__main__":
    main()
