# Demo walkthrough (synthetic data only)

Use this example to demonstrate the app without exposing anyone's health or billing information.

Paste the following into the bill text box:

```text
PROVIDER STATEMENT - SYNTHETIC EXAMPLE
Urgent care evaluation 150.00
Complete blood count 38.00
Chest X-ray two views 92.00
Total Charges $280.00
Patient Responsibility $65.00
```

Then:
1. Select **Review my bill**.
2. Confirm that three line items are parsed and the line-item sum is USD 280.00.
3. Enter USD 60.00 as the EOB patient responsibility and enable the comparison.
4. Review the USD 5.00 difference prompt.
5. Download the JSON summary.

This synthetic example demonstrates the workflow only. It does not represent typical prices, an actual claim, or a verified billing outcome.
