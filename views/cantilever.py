"""Cantilever beam with its load patch: a 3D view of this library."""

from cadbuildr.foundation import show
import importlib.util
from pathlib import Path

# The beam of examples/beam_three_ways.py, solved there three ways.
source = Path(__file__).resolve().parent.parent / "examples" / "beam_three_ways.py"
spec = importlib.util.spec_from_file_location("beam_three_ways", source)
example = importlib.util.module_from_spec(spec)
spec.loader.exec_module(example)

show(example.beam(200.0))
