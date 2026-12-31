from __future__ import annotations
import streamlit as st
from medbillclarity.analyzer import analyze_bill
from medbillclarity.parser import extract_pdf_text, parse_bill_text
from medbillclarity.report import build_report

st.set_page_config(page_title="MedBillClarity", page_icon="🧾", layout="wide")
st.title("🧾 MedBillClarity")
st.caption("Understand the numbers. Know what to ask. Keep control of your information.")
st.info("Educational prototype for US medical bills. It highlights items to verify; it cannot determine whether a bill is valid, detect fraud, or replace your provider/insurer.")
with st.sidebar:
    st.header("Privacy first")
    st.write("Analysis runs in this app session. Uploaded bills are not saved to a database.")
    st.warning("Remove names, addresses, dates of birth, account/member IDs, and other identifying details before uploading.")
    st.write("Scanned/image-only PDFs are not supported. Paste readable text instead.")
left, right = st.columns(2)
with left:
    st.subheader("1. Add your bill")
    uploaded = st.file_uploader("Upload a text-based PDF", type=["pdf"])
    pasted = st.text_area("Or paste the bill text", height=260, placeholder="Paste relevant bill text here…")
    bill_text = ""
    if uploaded is not None:
        try:
            bill_text = extract_pdf_text(uploaded.getvalue())
            st.success("PDF text extracted. Compare extracted values with your original bill.")
        except Exception as exc:
            st.error(str(exc))
    if pasted.strip():
        bill_text = pasted
with right:
    st.subheader("2. Optional EOB comparison")
    st.write("Enter the patient-responsibility amount shown on your insurer's Explanation of Benefits.")
    eob_value = st.number_input("EOB patient responsibility (USD)", min_value=0.0, value=0.0, step=1.0, format="%.2f")
    use_eob = st.checkbox("Compare this amount with my bill")
    st.caption("Compare documents for the same claim/services and processing stage.")
if st.button("Review my bill", type="primary", use_container_width=True):
    try:
        if not bill_text.strip():
            raise ValueError("Upload a readable PDF or paste bill text first.")
        parsed = parse_bill_text(bill_text)
        st.session_state["review_result"] = analyze_bill(parsed, eob_patient_responsibility=eob_value if use_eob else None)
    except Exception as exc:
        st.error(str(exc))
result = st.session_state.get("review_result")
if result:
    st.divider()
    st.header("Review summary")
    a, b, c = st.columns(3)
    a.metric("Parsed line items", result["line_item_count"])
    b.metric("Sum of parsed items", "USD {:,.2f}".format(result["parsed_line_item_sum"]))
    c.metric("Detected stated total", "Not found" if result["stated_total"] is None else "USD {:,.2f}".format(result["stated_total"]))
    if result["patient_responsibility"] is not None:
        st.metric("Detected patient responsibility", "USD {:,.2f}".format(result["patient_responsibility"]))
    st.subheader("Items worth checking")
    for finding in result["findings"]:
        with st.container(border=True):
            st.markdown("**{} · {}**".format(finding["severity"].upper(), finding["title"]))
            st.write(finding["detail"])
    if result["eob_comparison"]:
        comp = result["eob_comparison"]
        st.subheader("Bill vs. EOB")
        x, y, z = st.columns(3)
        x.metric("Bill amount", "USD {:,.2f}".format(comp["bill_patient_responsibility"]))
        y.metric("EOB amount", "USD {:,.2f}".format(comp["eob_patient_responsibility"]))
        z.metric("Difference", "USD {:,.2f}".format(comp["difference"]))
        st.write(comp["message"])
    st.subheader("Questions you can ask")
    questions = ["Could you provide a fully itemized statement with service dates and procedure/revenue codes?","Were these services submitted to my insurance, and were the latest adjustments applied?","Can you explain any repeated or unclear line items?","Does this balance reflect the insurer's latest Explanation of Benefits?","Are financial assistance, prompt-pay discounts, or payment-plan options available?"]
    for question in questions:
        st.write("• " + question)
    st.download_button("Download review summary (JSON)", data=build_report(result), file_name="medbillclarity-review.json", mime="application/json", use_container_width=True)
    st.caption(result["disclaimer"])
    if st.button("Clear this review from the current session"):
        st.session_state.pop("review_result", None)
        st.rerun()
st.divider()
st.caption("MedBillClarity · Local-first educational prototype · Verify extracted data against the original bill.")
