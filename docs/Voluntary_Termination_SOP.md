# Process Document: Voluntary Termination (Resignation) in Oracle HCM

**Owner:** HRIS | **Last Updated:** Dec 11, 2026 | **Review Cadence:** Annually, and after any Oracle quarterly update to Terminate Employment

Source: the HCM recording "Processing Voluntary Terminations in Oracle" (11 steps, Vanderbilt's Oracle test environment), checked against the HCM Academy course *Voluntary termination* (Section 5, Employee Changes; module Separations & Offboarding). Answers from the course owner on Dec 11, 2026 are marked **(confirmed)**.

### Purpose
End an employee's work relationship when they resign, so that pay stops on time, payroll is notified, access ends at the right moment, and the resignation letter is kept in the employee's document records.

### Scope
- **Included:** voluntary resignations entered by the HCM through Terminate Employment.
- **Excluded:** involuntary terminations (misconduct), reductions in force, and ending one of several assignments. Each has its own course in the Separations & Offboarding module.

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Send the resignation letter with the last day | Line manager | Line manager | Employee | HCM |
| Enter the termination in Oracle | HCM | HCM | Line manager | |
| Recommended for Rehire: No | HCM (enters it) | People, Culture, and Belonging (PCB) | Line manager | |
| Approve | BU-E approver, then HRIS | HRIS | | |
| Final pay | Payroll | Payroll | | HCM |

### Process Flow
```
Line manager sends resignation letter (with last day)
        |
        v
HCM: Our Workforce > Show More > Employment > Terminate Employment
        |  search name / work email / person number
        v
[1/4] When and why
   notification date -> termination date = last day
   action Resignation (type Voluntary) -> reason Voluntary Separation -> Continue
        |
        v
[2/4] Work relationship termination info
   Revoke User Access: After termination (Immediately only if today is the last day)
   Recommended for Rehire: Yes  (No only with PCB documentation)
   Recommendation Authorized By: blank when Yes
   Assignment Status Post Termination: End - Payroll Eligible
   Last Working Day: last day worked -> Continue
        |
        v
[3/4] Seniority dates (review only) -> Continue
        |
        v
[4/4] Comments and attachments: comment + resignation letter -> Submit
        |
        v
BU-E approver -> HRIS approves -> employee resigned, payroll notified
        |
        v
HCM: track in Created by Me; after approval, check Employment Info
```

### Detailed Steps

#### Step 1: Get the resignation letter
- **Who:** Line manager sends it; the HCM receives it.
- **When:** As soon as the employee resigns.
- **How:** Get the resignation letter or email. It must show the last day the employee will work at Vanderbilt.
- **Output:** Resignation letter with the last day, ready to attach.

#### Step 2: Open Terminate Employment
- **Who:** HCM.
- **How:** Home page > Our Workforce > Quick Actions > Show More > Employment > Terminate Employment. Search by name, work email, or person number. Check the business title, then select the name.
- **Output:** The When and why page (1 of 4) opens.

#### Step 3: Notification date
- **How:** Enter the day the employee told you they are resigning.

#### Step 4: Termination date
- **How:** Oracle copies the notification date. Change it to the last day. Example: notified 12/10, three weeks' notice, termination date 12/31. Oracle notes that the employee can see their termination details, because the type is voluntary.

#### Step 5: Action and reason
- **How:** What are you terminating: Work relationship. Termination Action: Resignation (Termination Type fills in as Voluntary). Termination Reason: **Voluntary Separation** for another opportunity or personal reasons **(confirmed)**. Other reasons on the list: Compensation - External Offer, Resignation - Military, Resignation in Lieu of Discharge for Misconduct, Resignation in Lieu of Discharge for Performance. Select Continue.

#### Step 6: Revoke User Access
- **How:** After termination (standard). Immediately only when today is the last day.

#### Step 7: Recommended for Rehire
- **How:** It defaults to Not Specified. Select Yes. A No requires official documentation from PCB, and a line manager can't decide it alone. Leave Recommendation Authorized By blank when the answer is Yes **(confirmed)**.

#### Step 8: Assignment Status Post Termination
- **How:** End - Payroll Eligible. Pay stops after the termination date, and payroll can still process final pay.

#### Step 9: Last Working Day
- **How:** The last day worked, from the line manager's notice. Select Continue.

#### Step 10: Seniority dates
- **How:** Review only. Select Continue.

#### Step 11: Comments and attachments, then Submit
- **How:** Comment, for example "[Employee] is resigning effective 12/31/2026." Attach the resignation letter. Select Submit.

#### Step 12: Approval
- **Who:** BU-E approver, then HRIS **(confirmed)**.
- **Output:** Once HRIS approves, the employee is resigned in Oracle and payroll is notified. There is no separate payroll request.

#### Step 13: Track the approval
- **How:** Created by Me on the Oracle home screen.

#### Step 14: Verify
- **How:** After approval, open Employment Info and confirm the termination shows on its effective date.

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| Today is the last day | Revoke User Access: Immediately. |
| Manager wants No for rehire | Don't enter No without official documentation from PCB. |
| Employee has more than one assignment | Check the business title before you select the person. If they keep another assignment, use End assignment instead (see the End assignment course). |
| Employee manages people | Move their direct reports to a new manager before the termination date. |
| Non-exempt employee | Make sure the final time card is approved. |
| Resignation in lieu of discharge | Not a standard resignation. Talk to your PCB consultant before you choose that reason. |
| Submitting near a payroll cutoff | Check the HCM Transaction Cutoff on the HR/Payroll Calendar so pay stops on time. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Terminations approved before the payroll cutoff | 100% | Approval date vs. HCM Transaction Cutoff |
| Overpayments after a resignation | 0 | Payroll overpayment report |
| Terminations with the resignation letter attached | 100% | Document Records audit |
| Rehire = No without PCB documentation | 0 | Report on Recommended for Rehire = No |

### Open Items (to confirm with HRIS)
- Page 4, Comments and attachments, wasn't shown in the recording. The field names come from the recording's narration.
- The full Termination Reason list for a resignation. Five reasons were visible in the recording.
- The recording was made in the TESTING environment (green header). Production screens may differ slightly.

### Related Documents
- HCM Academy course: Voluntary termination (`courses/voluntary-termination/`)
- Module: Separations & Offboarding (`modules/separations-offboarding/`)
- HR/Payroll Calendar (HCM Transaction Cutoff)
- Oracle: Terminations (Using Global Human Resources)
