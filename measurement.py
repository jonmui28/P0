from pathlib import Path
import json
import sys

request = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
x, y = request["inputs"]["x"], request["inputs"]["y"]
value = (x - 2.5) ** 2 + (y + 1.5) ** 2
Path(sys.argv[2]).write_text(json.dumps({"measurement_id": request["measurement_id"],
    "observations": {"objective": value}}) + "\n", encoding="utf-8")
