"""Operators — persistent, scheduled autonomous agents."""

from stray.operators.loader import load_operator
from stray.operators.manager import OperatorManager
from stray.operators.types import OperatorManifest

__all__ = ["OperatorManifest", "OperatorManager", "load_operator"]
