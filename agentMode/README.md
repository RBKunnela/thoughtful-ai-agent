# ARIA - Autonomous Reasoning & Intelligence Agent

> ARMOUR AgentMode Implementation

An autonomous AI agent that enhances the original Thoughtful AI Customer Support Agent with:

- **Alma-Memory**: Persistent, contextual memory system
- **Veritas-Framework**: Multi-strategy reasoning engine
- **Clara UI**: Beautiful, accessible interface design
- **Dynamic Learning**: Improves from user feedback

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Launch web UI
python main.py

# Or CLI mode
python main.py --cli

# Or API server
python main.py --api
```

## Architecture

```
agentMode/
├── main.py          # Entry point (Web/CLI/API)
├── agent.py         # ARIA agent class
├── memory.py        # Alma-Memory system
├── reasoning.py     # Veritas reasoning engine
├── knowledge.py     # Dynamic knowledge base
├── ui.py            # Clara-designed UI
├── config.py        # Configuration
└── data/            # Persistent storage
    ├── memory/      # Conversation memories
    └── logs/        # Reasoning logs
```

## Features

### Autonomous Reasoning

ARIA uses multiple reasoning strategies:

1. **Semantic Matching** - TF-IDF cosine similarity
2. **Contextual Reasoning** - Uses conversation history
3. **Compositional Reasoning** - Combines multiple knowledge items

### Persistent Memory

- **Short-term**: Current session conversations
- **Long-term**: Important facts and preferences
- **Automatic consolidation**: Promotes important memories

### Learning

- Learns from user feedback
- Expands knowledge base autonomously
- Tracks topic preferences

## Usage Modes

### Web UI (Default)

```bash
python main.py --port 7861 --share
```

Features:
- Beautiful Clara-designed interface
- Real-time chat with typing indicators
- Quick question buttons
- Session statistics
- Feedback collection

### CLI Mode

```bash
python main.py --cli
```

Commands:
- `quit` - Exit and save session
- `stats` - Show agent statistics
- `explain` - Explain last reasoning

### API Mode

```bash
python main.py --api
```

Endpoints:
- `GET /health` - Health check
- `GET /stats` - Agent statistics
- `POST /query` - Ask a question
- `POST /feedback` - Provide feedback

## Comparison with Original

| Feature | Original | ARIA |
|---------|----------|------|
| Matching | TF-IDF only | Multi-strategy |
| Memory | None | Persistent |
| Learning | None | Active |
| Context | None | Full history |
| UI | Basic | Clara design |
| Modes | Web only | Web/CLI/API |

## ARMOUR Integration

Built with ARMOUR framework agents:

- **Clara**: UI/UX design system
- **Helena**: Frontend testing
- **Victor**: Backend testing
- **Alex**: Data architecture

## License

MIT - Part of ARMOUR Framework
