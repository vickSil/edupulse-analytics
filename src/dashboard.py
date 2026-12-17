"""Build the offline, interactive dashboard from the cleaned dataset."""
from pathlib import Path
import json

def render_dashboard(students, events, metrics, output):
    merged = events.merge(students, on="student_id", validate="many_to_one")
    columns = ["student_id", "track", "cohort", "week", "attendance", "submitted", "score"]
    # Pandas JSON correctly converts missing numerical values to null.
    records = json.loads(merged[columns].to_json(orient="values"))
    payload = json.dumps({"rows": records, "quality": metrics}, ensure_ascii=False, allow_nan=False)
    # Prevent a dataset containing HTML from terminating the inert JSON element.
    payload = payload.replace("<", "\\u003c")
    template = Path(__file__).with_name("dashboard_template.html").read_text(encoding="utf-8")
    Path(output).write_text(template.replace("__EDUPULSE_DATA__", payload), encoding="utf-8")
