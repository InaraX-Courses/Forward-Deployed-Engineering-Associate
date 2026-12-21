# 03 Systems and rules
> **Fictional case.** Crescent Freight Services, its people, systems, numbers and data are invented for this course. Never use real client data or credentials in this project.

## Systems
| System | What it holds | Can you read it? | Can you write to it? | If it is down |
|---|---|---|---|---|
| Shared documents mailbox | Every document as it arrives (PDF, scan, phone photo) | Yes, through the mailbox | Yes: you can send mail | Clerks use their own inboxes |
| ClearTrack (shipment system, owner: Imran) | Shipments, declarations, status | Nightly CSV export only | No. The vendor refuses write access | Clerks work from the mailbox and paper |
| TradeGate (customs portal, run by customs) | Submitted declarations and rejection reasons | Through the web screen only | A person uploads by hand. No API | Submissions wait; CFS cannot control it |
| LedgerOne (accounting) | Demurrage invoices and payments | Reports by Finance | Finance only | Finance waits |
| Clerk checklist spreadsheets | Which clients usually forget which document | The clerks' own files | The clerks | Not applicable |

## Rules and constraints
- Client commercial documents are confidential. They may only go to providers CFS has approved, and processed inside the country.
- Customs law requires CFS to keep declaration records for five years.
- New software on the office network needs the Managing Director's approval and a ten working day review by the outside IT contractor.
- Clerks work in email, ClearTrack and TradeGate only. They have not used any other tool.
- Documents arrive as typed PDFs, scans and phone photos, in English, Arabic and Chinese.
