# MedBillClarity

[![Tests](https://github.com/ameniarouri-ops/MedBillClarity/actions/workflows/tests.yml/badge.svg)](https://github.com/ameniarouri-ops/MedBillClarity/actions/workflows/tests.yml)

**Make sense of a medical bill before you pay it.**

MedBillClarity is an educational, privacy-first prototype that helps US patients organize and review medical bills. It extracts readable text from PDFs or pasted text, summarizes charges, checks arithmetic, highlights items worth verifying, and compares a provider bill with an Explanation of Benefits (EOB).

> **Important:** This tool does not determine whether a bill is correct, provide legal/medical/insurance advice, or guarantee savings. Flags are prompts for questions—not proof of billing errors. Confirm details with your provider and insurer.

## Features

- Upload a provider bill PDF or paste its text.
- Extract common fields and line-item charges from readable text.
- Recalculate line-item totals and compare them with stated totals.
- Highlight review prompts: possible duplicate line items, unclear descriptions, and totals that do not reconcile.
- Optionally compare patient responsibility on a provider bill with an EOB amount.
- Generate a downloadable review summary (JSON) and a patient-friendly checklist of questions.
- Process files in memory; the app does not intentionally save uploaded documents or extracted text.

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit.

See [docs/DEMO_WALKTHROUGH.md](docs/DEMO_WALKTHROUGH.md) for a synthetic recruiter demo and [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for safe demo deployment guidance.

## Docker

```bash
docker compose up --build
```

Then open http://localhost:8501.

## Input guidance

- Upload a text-based PDF, or paste text from a bill. Scanned/image-only PDFs need OCR and are not supported in this version.
- Remove names, addresses, dates of birth, account numbers, insurance/member IDs, and other identifying details before uploading.
- Do not upload payment card details, passwords, or government identifiers.
- EOB comparison is manual: enter the patient-responsibility amounts shown on the bill and EOB.

## What the checks mean

| Check | What it does | What it does not mean |
|---|---|---|
| Arithmetic | Compares parsed line-item sum and displayed total | Does not prove the provider's total is wrong |
| Similar line items | Finds repeated descriptions/amounts | Repeated services can be legitimate |
| EOB comparison | Shows the difference between entered patient-responsibility amounts | Does not establish which document is authoritative |
| Review prompts | Suggests questions about unclear or large charges | Does not classify a bill as fraudulent |

Parsing is heuristic. Always verify extracted values against the original statement.

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

## Architecture

- `app.py`: Streamlit user interface.
- `medbillclarity/parser.py`: PDF/text extraction and heuristic parsing.
- `medbillclarity/analyzer.py`: deterministic checks and review prompts.
- `medbillclarity/report.py`: downloadable report serialization.
- `tests/`: automated unit tests using synthetic examples only.

GitHub Actions runs the test suite on pushes to `main` and pull requests.

## Privacy and security

The application is designed for local, session-only analysis. It does not include accounts, analytics, external AI APIs, or persistent patient-document storage. Uploaded content is handled in the running app process. Avoid deploying it publicly with real patient information without a privacy/security review, appropriate safeguards, and legal/compliance assessment.

## Limitations

- US billing formats vary widely; parsing may miss or misread fields.
- Scanned PDFs, images, complex tables, and password-protected PDFs are not supported.
- No insurer/provider integrations, coding validation, coverage determination, or live price comparisons.
- No clinical, legal, insurance, or financial conclusions.
- Synthetic tests do not establish real-world accuracy.

## License

MIT. See [LICENSE](LICENSE).
