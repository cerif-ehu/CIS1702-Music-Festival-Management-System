import json
import sys
import json
import datetime
from pathlib import Path

root = Path(__file__).resolve().parent.parent.parent # shows sys where the root is, so that files from core_components (sibling directory) can be reached - ceri
if str(root) not in sys.path:
	sys.path.insert(0, str(root))

from core_components.stage_management import stage_management as stage
from core_components.performer_management import performer_management as performer

allocation_file_path = Path(performer.__file__).parent / "performers.json"
stages_file = Path(stage.__file__).parent / "stages.json"
vendor_file_path = Path(__file__).parent / "performances.json"

stage_names = stage.stage_names
stage_capacities = stage.stage_capacities
stage_locations = stage.stage_locations