# Rodtep Claim Management for ERPNext

An open-source Frappe app from [FinByz Tech](https://finbyz.tech/erpnext) for Indian exporters on ERPNext. It books the RoDTEP and duty drawback you earn on each export Sales Invoice as a receivable, then closes those receivables with a claim when the scrip is issued or the drawback reaches your bank.

Full guide: [Rodtep Claim Management for ERPNext](https://finbyz.tech/erpnext/apps/rodtep-claim-erpnext)
Frappe Cloud Marketplace: [rodtep_claim_management](https://cloud.frappe.io/marketplace/apps/rodtep_claim_management)

## What the app adds

- **Sales Invoice Item fields:** FOB Value, FOB Value (INR), Rodtep Rate, Rodtep Value. When freight, insurance, the drawback rate or the RoDTEP rate changes, FOB is worked out as amount less freight and insurance (in INR at the invoice exchange rate), and both rates are applied to the INR FOB value.
- **Sales Invoice fields:** Total FOB Value, Freight, Insurance, Total Duty Drawback, Total Rodtep (summed on save), and links to the two Journal Entries below.
- **On Sales Invoice submit:** a Journal Entry of type `Duty Drawback Entry` (debit drawback receivable, credit drawback income) and one of type `RODTEP Entry` (debit RoDTEP receivable, credit RoDTEP income). Cancelling the invoice cancels both.
- **Company fields:** RoDTEP receivable account, income account and cost centre.
- **RODTEP Claim** (submittable, named by scrip number): **Get Rodtep Entries** lists the `RODTEP Entry` journals in a date range, with shipping bill number, that are not in another claim. On submit it makes one Journal Entry that credits the receivable against each entry and debits the scrip account.
- **Duty DrawBack Claim** (submittable): the same flow for drawback, with the bank account as credit account and an optional round-off account and amount.
- **My Bank Account:** a simple record for bank details.

Some field names say `meis`, the older scheme. They hold RoDTEP values.

## Before you install

The app does not create every field it uses:

- Sales Invoice Item: `freight`, `insurance`, `duty_drawback_rate`, `duty_drawback_amount`
- Company: `duty_drawback_receivable_account`, `duty_drawback_income_account`, `duty_drawback_cost_center`
- Sales Invoice: `shipping_bill_number` (from India Compliance)

In our own setup the first two groups come from the FinByz [EXIM app](https://github.com/finbyz/exim). The EXIM app already includes RODTEP Claim and Duty DrawBack Claim, so a site that runs EXIM does not need this app. On a site without EXIM, add those fields first, with the same field names.

The Journal Entry voucher type list must also include `RODTEP Entry` and `Duty Drawback Entry`.

## Set-up and first use

1. Create a receivable account, an income account and a cost centre for RoDTEP, and the same three for drawback.
2. Link all six in Company.
3. Make an export Sales Invoice, enter freight, insurance, the drawback rate and the RoDTEP rate on each item, then save and submit. Two Journal Entries are made and linked on the invoice.
4. When a scrip is issued, make a RODTEP Claim, set the date range and company, press **Get Rodtep Entries**, remove rows the scrip does not cover, set the scrip account as Credit Account and submit.
5. When drawback reaches the bank, make a Duty DrawBack Claim the same way with the bank account as Credit Account.

Selling a scrip is a normal Sales Invoice for an item such as "RODTEP License" whose income account is the scrip account. Using a scrip against import duty is a manual Journal Entry. The app does not file with DGFT or ICEGATE.

## Installation

```bash
bench get-app https://github.com/finbyz/rodtep_claim_management --branch version-15
bench --site your-site install-app rodtep_claim_management
```

## Supported versions

| Branch | ERPNext |
| --- | --- |
| `version-14` | 14 |
| `version-15` | 15 |

Both branches, and `master`, hold the same code, last changed in June 2023. There is no `version-16` branch. On ERPNext 16, use the [EXIM app](https://github.com/finbyz/exim), which has the same claim documents.

## Licence

GNU General Public License v3. The license.txt file on this branch still says MIT and is being corrected in a separate pull request.

## Support

Built and maintained by [FinByz Tech](https://finbyz.tech/erpnext), an ERPNext partner founded in 2016. More apps: [ERPNext apps by FinByz](https://finbyz.tech/erpnext/apps). Need help with setup or changes? [Contact us](https://finbyz.tech/contact).
