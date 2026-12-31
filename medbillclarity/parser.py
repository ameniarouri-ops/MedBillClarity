"""Heuristic extraction for readable provider-bill PDFs and pasted text."""
from dataclasses import dataclass
from io import BytesIO
import re
from pypdf import PdfReader

@dataclass
class LineItem:
    description: str
    amount: float

@dataclass
class ParsedBill:
    text: str
    line_items: list[LineItem]
    stated_total: float | None
    patient_responsibility: float | None

MONEY = r"\$?\s*([0-9,]+\.\d{2})"
def _amount(value: str) -> float:
    return float(value.replace(",", "").replace("$", "").strip())

def extract_pdf_text(data: bytes) -> str:
    if not data:
        raise ValueError("The uploaded PDF is empty.")
    if len(data) > 10 * 1024 * 1024:
        raise ValueError("PDF is too large. Maximum supported size is 10 MB.")
    reader = PdfReader(BytesIO(data), strict=False)
    if reader.is_encrypted:
        raise ValueError("Password-protected PDFs are not supported.")
    text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    if not text:
        raise ValueError("No selectable text found. This may be a scanned PDF; paste its text instead.")
    return text

def parse_bill_text(text: str) -> ParsedBill:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Please provide bill text.")
    if len(text) > 200_000:
        raise ValueError("Text is too long. Limit input to 200,000 characters.")
    items = []
    for raw in text.splitlines():
        line = re.sub(r"\s+", " ", raw).strip()
        match = re.search(MONEY + r"\s*$", line)
        if not match:
            continue
        desc = line[:match.start()].strip(" :-\t")
        if len(desc) < 3 or any(w in desc.lower() for w in ("total", "balance", "amount due", "patient responsibility", "insurance paid", "payment")):
            continue
        try:
            items.append(LineItem(desc[:160], round(_amount(match.group(1)), 2)))
        except ValueError:
            continue
    def find_amount(labels):
        for label in labels:
            match = re.search(label + r".{0,35}?" + MONEY, text, flags=re.I)
            if match:
                return round(_amount(match.group(1)), 2)
        return None
    total = find_amount((r"(?:grand\s+)?total\s+(?:charges|amount)?", r"total\s+amount", r"amount\s+due"))
    responsibility = find_amount((r"patient\s+responsibility", r"you\s+owe", r"patient\s+balance", r"balance\s+due"))
    return ParsedBill(text, items, total, responsibility)
