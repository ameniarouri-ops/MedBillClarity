import pytest
from medbillclarity.parser import parse_bill_text

def test_parse_bill():
    bill = parse_bill_text('Office visit 125.00\nLab panel $45.00\nTotal Charges $170.00\nPatient Responsibility $35.00')
    assert len(bill.line_items) == 2
    assert bill.stated_total == 170.0
    assert bill.patient_responsibility == 35.0

def test_empty_text():
    with pytest.raises(ValueError):
        parse_bill_text(' ')
