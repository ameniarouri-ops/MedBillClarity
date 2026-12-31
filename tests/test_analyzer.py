from medbillclarity.analyzer import analyze_bill
from medbillclarity.parser import LineItem, ParsedBill

def test_mismatch_flag():
    bill = ParsedBill('', [LineItem('Office visit', 100)], 120, 40)
    assert any('reconcile' in x['title'].lower() for x in analyze_bill(bill)['findings'])

def test_eob_difference():
    bill = ParsedBill('', [], 100, 30)
    assert analyze_bill(bill, 20)['eob_comparison']['difference'] == 10
