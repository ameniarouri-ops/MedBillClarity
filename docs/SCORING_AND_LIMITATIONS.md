# Review logic and limitations

MedBillClarity does not calculate a fraud probability or issue a correctness verdict. It uses transparent, deterministic prompts only:

- **Arithmetic reconciliation:** compares the sum of simple parsed line items with a detected displayed total. Missing rows, adjustments, credits, taxes, and parser mistakes can explain differences.
- **Repeated descriptions and amounts:** surfaces identical parsed rows for manual review. Repeated billing can be legitimate.
- **Short descriptions:** suggests asking the provider for service dates and procedure/revenue codes.
- **EOB comparison:** subtracts the manually entered EOB patient-responsibility amount from the detected bill amount. Documents may reflect different processing stages or claims.

## Parsing constraints

The parser supports selectable text from PDFs and pasted text. It expects common US dollar formats and simple one-line charges ending in a two-decimal amount. It is not a full medical-billing parser. OCR, complex tables, CPT/HCPCS validation, insurer rules, negotiated rates, and coverage decisions are out of scope.

## Safe interpretation

Every finding is a prompt to verify information with the provider or insurer. No finding proves an error, overcharge, misconduct, or fraud. No automated finding does not mean the bill is correct. Users should compare extracted values with the original statement.

## Privacy posture

No database, user account, external AI API, telemetry, or third-party document upload is included. Uploaded bytes and extracted text are handled in the Streamlit process. Local-only use is recommended. Do not deploy with real patient data without a qualified privacy, security, and legal review.
