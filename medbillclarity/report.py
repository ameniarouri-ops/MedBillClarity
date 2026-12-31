"""Generate a downloadable review summary."""
import json
from datetime import datetime, timezone
def build_report(analysis: dict) -> bytes:
    payload = {"application":"MedBillClarity","generated_at_utc":datetime.now(timezone.utc).isoformat(),"notice":"Educational aid only; not medical, legal, insurance, or financial advice.","analysis":analysis}
    return json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8")
