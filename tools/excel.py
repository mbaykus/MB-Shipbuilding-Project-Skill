"""Load the standalone skill's Excel policy once for all repository tools."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = Path(__file__).resolve().parents[1] / 'skills/mb-shipbuilding-project-skill/intake.py'
_spec = spec_from_file_location('mb_intake', _path)
form = module_from_spec(_spec)
_spec.loader.exec_module(form)
