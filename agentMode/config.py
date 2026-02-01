"""
ARMOUR AgentMode Configuration
Configuration for the autonomous AI agent with memory and reasoning.
"""

from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
import json

# Paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
MEMORY_DIR = DATA_DIR / "memory"
LOGS_DIR = DATA_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
MEMORY_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)


@dataclass
class AgentConfig:
    """Configuration for the autonomous agent."""

    # Agent identity
    name: str = "ARIA"
    version: str = "1.0.0"
    description: str = "Autonomous Reasoning & Intelligence Agent"

    # Memory settings (Alma-Memory inspired)
    memory_enabled: bool = True
    memory_file: Path = field(default_factory=lambda: MEMORY_DIR / "conversations.json")
    max_memory_items: int = 1000
    memory_decay_days: int = 30

    # Reasoning settings (Veritas-Framework inspired)
    reasoning_enabled: bool = True
    confidence_threshold: float = 0.4
    reasoning_depth: int = 3

    # Learning settings
    learning_enabled: bool = True
    learn_from_feedback: bool = True
    auto_expand_knowledge: bool = True

    # Similarity matching
    similarity_threshold: float = 0.3
    use_semantic_expansion: bool = True

    # UI settings
    theme: str = "clara_dark"
    accent_color: str = "#6366f1"  # Indigo

    def save(self, path: Optional[Path] = None):
        """Save configuration to JSON."""
        path = path or (DATA_DIR / "config.json")
        with open(path, 'w') as f:
            json.dump(self.__dict__, f, indent=2, default=str)

    @classmethod
    def load(cls, path: Optional[Path] = None) -> "AgentConfig":
        """Load configuration from JSON."""
        path = path or (DATA_DIR / "config.json")
        if path.exists():
            with open(path) as f:
                data = json.load(f)
                return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
        return cls()


# Default configuration
config = AgentConfig()
