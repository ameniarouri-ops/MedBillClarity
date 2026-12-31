"""Transparent deterministic checks; findings are prompts, not verdicts."""
from collections import Counter
from .parser import ParsedBill

def analyze_bill(bill: ParsedBill, eob_patient_responsibility: float | None = None, tolerance: float = 0.02) -> dict:
    findings = []
    line_sum = round(sum(x.amount for x in bill.line_items), 2)
    if bill.line_items and bill.stated_total is not None:
        diff = round(bill.stated_total - line_sum, 2)
        if abs(diff) > tolerance:
            findings.append({"severity":"review","title":"Line items do not reconcile with the stated total","detail":"Parsed items total USD {:.2f}; detected stated total is USD {:.2f} (difference USD {:.2f}). Check adjustments, credits, taxes, or unparsed rows.".format(line_sum,bill.stated_total,diff)})
    counts = Counter((x.description.casefold(), x.amount) for x in bill.line_items)
    for (desc, amount), count in counts.items():
        if count > 1:
            findings.append({"severity":"check","title":"Repeated line item","detail":'"{}" appears {} times at USD {:.2f} each. Confirm whether each entry is a separate service.'.format(desc,count,amount)})
    vague = [x for x in bill.line_items if len(x.description.split()) <= 2]
    if vague:
        findings.append({"severity":"question","title":"Descriptions may need clarification","detail":"{} parsed item(s) have short descriptions. Ask for service dates and procedure/revenue codes.".format(len(vague))})
    if bill.patient_responsibility is not None and bill.stated_total is not None and bill.patient_responsibility > bill.stated_total + tolerance:
        findings.append({"severity":"review","title":"Patient responsibility exceeds detected total","detail":"Verify the extracted amounts and ask the billing office to explain the statement."})
    comparison = None
    if eob_patient_responsibility is not None and bill.patient_responsibility is not None:
        delta = round(bill.patient_responsibility - eob_patient_responsibility, 2)
        comparison = {"bill_patient_responsibility":bill.patient_responsibility,"eob_patient_responsibility":eob_patient_responsibility,"difference":delta,"message":"Amounts match within tolerance." if abs(delta)<=tolerance else "Amounts differ. Confirm both documents relate to the same claim, services, and processing stage."}
    if not findings:
        findings.append({"severity":"info","title":"No automated review prompts found","detail":"This does not confirm that the bill is correct. Review services, dates, adjustments, and patient responsibility."})
    return {"line_item_count":len(bill.line_items),"parsed_line_item_sum":line_sum,"stated_total":bill.stated_total,"patient_responsibility":bill.patient_responsibility,"eob_comparison":comparison,"findings":findings,"disclaimer":"Automated prompts are not proof of an error or fraud. Verify amounts against original documents and contact the provider/insurer."}
