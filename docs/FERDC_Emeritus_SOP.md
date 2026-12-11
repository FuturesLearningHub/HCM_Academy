# Process Document: FERDC Setup and the Move from FERDC to Emeritus in Oracle HCM

**Owner:** HRIS | **Last Updated:** Dec 11, 2026 | **Review Cadence:** Annually, before the 08/16 FERDC cycle

Source: the HCM process document "HCM Processing: Faculty Early Retirement (FERDC)". There is no recording for this process. Answers from the course owner on Dec 11, 2026 are marked **(confirmed)**. Courses: *Faculty early retirement (FERDC)* and *FERDC to Emeritus* (Section 6, Special Populations; module Faculty & Academic Appointments).

### Purpose
Set up a faculty member who fully retires and keeps health insurance for a set period (FERDC), with the right position, payroll, costing, and retirement incentive; then move them to Professor Emeritus when FERDC ends, without a termination and rehire.

### Scope
- **Included:** FERDC setup (standard 08/16 and off-cycle 01/01), the Faculty Assisted Retirement award, and the move from FERDC to Emeritus, including the May 2024 exception for a second ongoing assignment.
- **Excluded:** benefits enrollment, the retirement agreement itself, and Emeritus appointments for faculty who were never in FERDC.

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Confirm FERDC eligibility / Emeritus approval | HCM | Faculty affairs | Department chair | |
| Position, payroll, costing, award, Change Assignment | HCM **(confirmed)** | HCM | HRIS | |
| Approve | BU-E approver, then HRIS **(confirmed)** | HRIS | | |
| Pay the incentive (September 30) | Payroll | Payroll | | HCM |

### Process Flow: FERDC Setup
```
Confirm FERDC: fully retiring, keeps health insurance for a set period
        |
        v
Phase 1  Positions > Edit > Update
         date 08/16 (standard) or 01/01 (off-cycle), reason Assignment Category
         Job 9960 Faculty Early Retirement Participant
         Name Fclty Early Rtment Defrd, Univ
         Assignment Category Faculty FERDC Program, Full-Time -> Submit
        |
        v
Phase 2  Payroll relationship: Regular Monthly
        |
        v
Phase 3  Costing, assignment level: 100% 380.05.38100.(blank).300.000.000.VUI
         12/31 retirees: also element level, FAR Earnings Results, account 5110
        |
        v
Phase 4  Wait for the position update to sync
         Individual Compensation: Faculty Retirement > Faculty Assisted Retirement
         dated 09/01, pays 09/30 (FAR Earnings Results)
         Off-cycle (01/01): no award (confirmed)
        |
        v
BU-E approver -> HRIS -> Created by Me -> Employment Info
```

### Process Flow: FERDC to Emeritus
```
FERDC ending + Emeritus appointment approved
        |
        +-- Second ongoing assignment? -- yes --> Terminate both, rehire into the Other (ongoing) assignment. Done.
        |
        no
        v
Positions > Edit > Update, day after FERDC ends (confirmed), reason Assignment Category
   FERDC -> Professor Emeritus -> Submit
        |
        v
Change Assignment, same date: Emeritus, Active - No Payroll, part-time, 0 hours -> Submit
   (never Termination/Rehire or End/Add)
        |
        v
BU-E approver -> HRIS -> Created by Me -> Employment Info
```

### Detailed Steps: FERDC Setup

#### Step 1: Confirm FERDC applies
- **Who:** HCM
- **How:** The faculty member fully retires and keeps health insurance for a defined period after the retirement date. Includes the Early Retirement Incentive (lump payout) and full retirement with benefit continuation.

#### Step 2: Update the position (Phase 1)
- **How:** Our Workforce > Show More > Workforce Structures > Positions. Open the position, Edit > Update. Effective date 08/16 (standard) or 01/01 (off-cycle); Action Reason: Assignment Category. Job 9960 Faculty Early Retirement Participant; Name Fclty Early Rtment Defrd, Univ; Assignment Category Faculty FERDC Program; Full-Time. Comment, Submit.

#### Step 3: Payroll relationship (Phase 2)
- **How:** Set the payroll to Regular Monthly.

#### Step 4: Costing (Phase 3)
- **How:** Assignment level, 100%: 380.05.38100.(blank).300.000.000.VUI. Leave the Account segment blank. For 12/31 retirees, add element level costing: element FAR Earnings Results, account 5110.

#### Step 5: Retirement incentive award (Phase 4)
- **When:** After the position update is approved and has synced to the assignment.
- **How:** Individual Compensation > Faculty Retirement > Faculty Assisted Retirement, dated September 1 so it pays September 30, through FAR Earnings Results. No award for an off-cycle (01/01) FERDC **(confirmed)**.

#### Step 6: Approval and checks
- **How:** BU-E approver, then HRIS. Track in Created by Me; after approval, check Employment Info.

### Detailed Steps: FERDC to Emeritus

#### Step 1: Confirm
- FERDC is ending and the Emeritus appointment is approved. Effective date for both changes: the day after FERDC ends **(confirmed)**.

#### Step 2: Exception (May 2024)
- If the faculty member also has a second ongoing assignment: terminate both assignments, then rehire into the Other (ongoing) assignment only. Skip the remaining steps.

#### Step 3: Position update
- Positions > Edit > Update. Reason: Assignment Category. FERDC to Professor Emeritus. Submit.

#### Step 4: Change Assignment
- Same date. Assignment Category Emeritus; Assignment Status Active - No Payroll; part-time; Working Hours 0. Submit. Never process as Termination/Rehire or End/Add.

#### Step 5: Approval and checks
- BU-E approver, then HRIS. Track in Created by Me; after approval, check Employment Info.

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| Off-cycle FERDC (01/01) | Position date 01/01. No Faculty Assisted Retirement award. |
| Retirement date 12/31 | Add element level costing (FAR Earnings Results, account 5110) as well as assignment level. |
| Award option not available | The position update hasn't synced yet. Wait until it is approved and reaches the assignment. |
| FERDC ending, second ongoing assignment | Terminate both, rehire into the Other assignment. |
| Someone suggests terminate and rehire as Emeritus | Don't. Use the position update and Change Assignment. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| FERDC awards paid on September 30 | 100% of standard-cycle FERDCs | Payroll results, FAR Earnings Results |
| Assignment costing with a blank Account segment | 100% | Costing audit of job 9960 |
| Emeritus moves done without termination/rehire | 100%, except the documented exception | Work relationship history |

### Open Items
- The Oracle pages for payroll relationship, costing, and Individual Compensation in the explainer are rebuilt from standard Oracle; check labels against Vanderbilt's screens.
- Where the incentive amount comes from, and who sends it to the HCM.
- What "Section 3 / FAR Earnings Results" means on the award.
- The Professor Emeritus job and position to select, and the Change Assignment action and reason.

### Related Documents
- HCM Academy courses: Faculty early retirement (FERDC); FERDC to Emeritus
- HCM Academy courses: Update a position; Change Assignment; Terminate multiple assignments
