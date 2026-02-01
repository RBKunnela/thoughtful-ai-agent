# Thoughtful AI Customer Support Agent

A conversational AI agent that answers questions about Thoughtful AI's healthcare automation products using semantic similarity matching.

## Features

- **Semantic Matching**: Uses TF-IDF vectorization with cosine similarity to find the best matching answer from the knowledge base
- **Fallback Handling**: Gracefully handles unrecognized queries with helpful guidance
- **Web UI**: Clean, responsive chat interface built with Gradio
- **Example Questions**: Pre-loaded examples to help users get started

## Quick Start

### Option 1: Local Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the agent
python agent.py
```

The app will launch at `http://localhost:7860`

### Option 2: Repl.it

1. Create a new Python Repl
2. Upload `agent.py` and `requirements.txt`
3. Click "Run"

## How It Works

1. **User Input**: User types a question in the chat interface
2. **Similarity Matching**: The agent vectorizes the query using TF-IDF and computes cosine similarity against predefined questions
3. **Response Selection**:
   - If similarity score >= 0.3: Returns the matched answer from the knowledge base
   - Otherwise: Returns a helpful fallback message listing available topics
4. **Display**: Response is shown in the chat interface

## Knowledge Base

The agent can answer questions about:

| Agent | Full Name | Description |
|-------|-----------|-------------|
| EVA | Eligibility Verification Agent | Automates patient eligibility and benefits verification |
| CAM | Claims Processing Agent | Streamlines claims submission and management |
| PHIL | Payment Posting Agent | Automates payment posting and reconciliation |

## Project Structure

```
thoughtful-ai-agent/
├── agent.py           # Main application code
├── requirements.txt   # Python dependencies
└── README.md          # Documentation
```

## Technical Details

- **Language**: Python 3.9+
- **UI Framework**: Gradio
- **Similarity Algorithm**: TF-IDF with cosine similarity (scikit-learn)
- **Threshold**: 0.3 (configurable in code)

## Example Queries

- "What does EVA do?"
- "Tell me about the claims processing agent"
- "How does PHIL work?"
- "What are the benefits of using Thoughtful AI?"
- "Tell me about Thoughtful AI's agents"
