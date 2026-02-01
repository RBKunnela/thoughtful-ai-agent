#!/usr/bin/env python3
"""
ARMOUR AgentMode - Main Entry Point
Autonomous AI Agent with Memory and Reasoning

Usage:
    python main.py              # Launch web UI
    python main.py --cli        # Launch CLI mode
    python main.py --api        # Launch API server
"""

import argparse
import sys
import os
from pathlib import Path

# Fix Windows console encoding
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from agent import ARIAAgent
from ui import launch_app, create_chat_interface
from config import config


def run_cli():
    """Run agent in CLI mode."""
    agent = ARIAAgent()

    print("\n" + "="*60)
    print(f"  {agent.name} v{agent.version}")
    print("  Autonomous Reasoning & Intelligence Agent")
    print("="*60)
    print("\nType 'quit' to exit, 'stats' to see statistics,")
    print("'explain' to see reasoning for last query.\n")

    last_query = ""

    while True:
        try:
            user_input = input("\n[You]: ").strip()

            if not user_input:
                continue

            if user_input.lower() == 'quit':
                print("\nGoodbye! Session saved.")
                agent.memory.consolidate()
                break

            if user_input.lower() == 'stats':
                stats = agent.get_stats()
                print("\n[Stats] Agent Statistics:")
                print(f"  Conversations: {stats['agent']['conversations']}")
                print(f"  Memory (short-term): {stats['memory']['short_term_count']}")
                print(f"  Memory (long-term): {stats['memory']['long_term_count']}")
                print(f"  Knowledge items: {stats['knowledge']['total_items']}")
                continue

            if user_input.lower() == 'explain' and last_query:
                explanation = agent.get_reasoning_explanation(last_query)
                print(f"\n[Reasoning] Explanation:\n{explanation}")
                continue

            # Get response
            response = agent.respond_with_details(user_input)
            last_query = user_input

            print(f"\n[ARIA]: {response.message}")

            # Show confidence indicator
            confidence_bar = "█" * int(response.confidence * 10) + "░" * (10 - int(response.confidence * 10))
            print(f"\n   [{confidence_bar}] {response.confidence:.0%} confidence | Strategy: {response.reasoning_used}")

        except KeyboardInterrupt:
            print("\n\nInterrupted. Saving session...")
            agent.memory.consolidate()
            break
        except Exception as e:
            print(f"\n[Error]: {e}")


def run_api():
    """Run agent as API server (FastAPI)."""
    try:
        from fastapi import FastAPI, HTTPException
        from pydantic import BaseModel
        import uvicorn
    except ImportError:
        print("FastAPI not installed. Run: pip install fastapi uvicorn")
        sys.exit(1)

    app = FastAPI(
        title="ARIA API",
        description="Autonomous Reasoning & Intelligence Agent API",
        version="1.0.0"
    )

    agent = ARIAAgent()

    class QueryRequest(BaseModel):
        message: str
        session_id: str = None

    class QueryResponse(BaseModel):
        response: str
        confidence: float
        strategy: str
        sources_used: int

    class FeedbackRequest(BaseModel):
        query: str
        response: str
        helpful: bool

    @app.get("/health")
    async def health():
        return {"status": "healthy", "agent": agent.name, "version": agent.version}

    @app.get("/stats")
    async def stats():
        return agent.get_stats()

    @app.post("/query", response_model=QueryResponse)
    async def query(request: QueryRequest):
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Empty message")

        result = agent.respond_with_details(request.message)

        return QueryResponse(
            response=result.message,
            confidence=result.confidence,
            strategy=result.reasoning_used,
            sources_used=result.sources_used
        )

    @app.post("/feedback")
    async def feedback(request: FeedbackRequest):
        agent.provide_feedback(
            helpful=request.helpful,
            query=request.query,
            response=request.response
        )
        return {"status": "recorded"}

    print(f"\n>>> Starting ARIA API Server...")
    print(f"    Documentation: http://localhost:8000/docs\n")

    uvicorn.run(app, host="0.0.0.0", port=8000)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="ARIA - Autonomous Reasoning & Intelligence Agent"
    )
    parser.add_argument(
        "--cli",
        action="store_true",
        help="Run in CLI mode"
    )
    parser.add_argument(
        "--api",
        action="store_true",
        help="Run as API server"
    )
    parser.add_argument(
        "--share",
        action="store_true",
        help="Create public share link (web mode)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=7861,
        help="Port for web UI (default: 7861)"
    )

    args = parser.parse_args()

    if args.cli:
        run_cli()
    elif args.api:
        run_api()
    else:
        print(f"\n>>> Launching ARIA Web Interface on port {args.port}...")
        launch_app(share=args.share, server_port=args.port)


if __name__ == "__main__":
    main()
