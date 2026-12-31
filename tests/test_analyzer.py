from medbillclarity.analyzer import analyze_bill
from medbillclarity.parser import LineItem, ParsedBill

def test_mismatch_flag():
    bill = ParsedBill('', [LineItem('Office visit', 100)], 120, 40)
    assert any('reconcile' in x['title'].lower() for x in analyze_bill(bill)['findings'])

def test_eob_difference():
    bill = ParsedBill('', [], 100, 30)
    assert analyze_bill(bill, 20)['eob_comparison']['difference'] == 10

def test_duplicate_item_is_a_review_prompt():
    bill = ParsedBill('', [LineItem('Lab panel', 25), LineItem('Lab panel', 25)], 50, 10)
    result = analyze_bill(bill)
    assert any(x['title'] == 'Repeated line item' for x in result['findings'])
    assert 'fraud' in result['disclaimer'].lower()

def test_no_flags_does_not_certify_correctness():
    result = analyze_bill(ParsedBill('', [], None, None))
    assert result['findings'][0]['severity'] == 'info'
    assert 'does not confirm' in result['findings'][0]['detail']
