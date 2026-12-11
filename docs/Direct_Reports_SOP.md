# Process Document: Moving Direct Reports to a New Manager in Oracle HCM

**Owner:** HRIS | **Last Updated:** Dec 11, 2026 | **Review Cadence:** Annually, and after any Oracle quarterly update to Direct Reports

Source: the HCM recording "Managing Direct Reports Transfers in Oracle" (18 steps, Vanderbilt's Oracle test environment), checked against the HCM Academy course *Direct Reports* (Section 5, Employee Changes; module Assignment Management). Answers from the course owner on Dec 11, 2026 are marked **(confirmed)**.

### Purpose
Move some or all of a manager's direct reports to a new manager in one transaction, so approvals, time card sign off, and reporting lines go to someone who is still in the role.

### Scope
- **Included:** moving two or more of one manager's reports to a new manager, through the Direct Reports quick action on the current manager's record.
- **Excluded:** changing the manager for one person (use Change Manager on that person), granting manager roles or UKG approver setup, and terminating the old manager (a separate course, done after the move).

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Send the email or document that approves the move | Department leader or line manager | Department leader | HCM | |
| Enter the move in Oracle | HCM | HCM | Current and new manager | |
| Approve | BU-E approver, then HRIS **(confirmed)** | HRIS | | |
| Confirm the new manager on the records | HCM | HCM | | Moved employees, new manager |

### Process Flow
```
Approving email or document (who moves, from whom, to whom, why)
        |
        v
HCM: Our Workforce > Show More > Employment > Direct Reports
        |  search for the CURRENT manager, select their name
        v
[1/6] Info to include: Comments and attachments -> Continue
        |
        v
[2/6] When and why
   When do these changes start? = date the new manager takes over
   What's the way to make these changes? = Manager Change (fills in)
   Why? Change Line Manager | End of Assignment for Manager |
        Correct Invalid Supervisor Assignments Process -> Continue
        |
        v
[3/6] Existing reports
   Select All, or check only the people who move (Total Reports Selected)
   Search for proposed manager -> select
   Proposed Managers list: delete anyone who stays -> Continue
        |
        v
[4/6] Direct reports: leave empty unless adding reports -> Continue
        |
        v
[5/6] Comments and attachments: comment + approving email (required) -> Submit
        |
        v
BU-E approver -> HRIS approves -> reports move on the start date
        |
        v
HCM: track in Created by Me; after approval, check Employment Info
```

### Detailed Steps

#### Step 1: Decide: one employee or a team?
- **Who:** HCM
- **When:** When a manager change is requested.
- **How:** One person: use Change Manager on that person. Several of one manager's reports: use Direct Reports on their current manager.
- **Output:** The right action.

#### Step 2: Get the approving email or document
- **Who:** HCM, from the department leader or line manager.
- **When:** Before opening Oracle.
- **How:** It must say which people move, from which manager to which manager, and why. It is **required** and is attached in Step 11 **(confirmed)**.
- **Output:** The email or document, saved as a file.

#### Step 3: Open Direct Reports and select the current manager
- **Who:** HCM
- **How:** Home > Our Workforce > Quick Actions > Show More > Employment > Direct Reports. Search for the current manager (the person whose reports are moving) and select their name.
- **Output:** The Direct Reports guided flow for that manager.

#### Step 4: Info to include
- **How:** Select Comments and attachments, then Continue.

#### Step 5: When and why: start date
- **How:** Enter the date the new manager takes over. If the current manager is leaving, use a date on or before their last day. "What's the way to make these changes?" fills in as Manager Change, the only action here.

#### Step 6: Reason
- **How:** Choose the reason, then Continue **(confirmed)**:
  - Change Line Manager (CHG_LINE_MGR): most moves.
  - End of Assignment for Manager (MANAGER_END_ASG): the manager is leaving or ending their assignment.
  - Correct Invalid Supervisor Assignments Process (CORRECT_INVALID_SUP_ASG_PROC): only to fix a wrong manager on record.

#### Step 7: Existing reports
- **How:** The page lists everyone who reports to the manager on the start date. Select All to move the whole team, or check only the people who move. Total Reports Selected shows the count.

#### Step 8: Proposed manager
- **How:** In Search for proposed manager, type the new manager's name and select them from the list. Check job and work unit to pick the right person.

#### Step 9: Check the Proposed Managers list
- **How:** The new manager shows with the selected people. Select the delete icon next to anyone who should not move; they stay with the current manager. Then Continue.

#### Step 10: Direct reports page
- **How:** This page adds people as reports to the current manager. When you are only moving people away, leave it empty and Continue.

#### Step 11: Comment, attachment, Submit
- **How:** Add a comment such as "Manager change for employees, effective 12/14/2026." Drag and drop the approving email or document. Select Submit.
- **Output:** A pending transaction.

#### Step 12: Approval
- **Who:** Business unit entity (BU-E) approver, then HRIS **(confirmed)**.
- **Output:** After HRIS approves, the employees report to the new manager from the start date.

#### Step 13: Track the approval
- **How:** Open Created by Me on the Oracle home screen.

#### Step 14: Check the records
- **How:** After approval, open a few moved employees in Employment Info and confirm their Line Manager on the start date.

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| Only one employee changes manager | Use Change Manager on that employee, not Direct Reports. |
| The current manager is leaving Vanderbilt | Move the team first, effective on or before the manager's last day, with End of Assignment for Manager. Then terminate the manager. |
| More than 50 reports move | Oracle moves at most 50 at a time on these pages. Split into batches. |
| Reports go to different new managers | Select the first group and its proposed manager; repeat for each group, or submit separate transactions. |
| Someone was selected by mistake | Delete them from the Proposed Managers list before Continue. |
| No approving email exists | Get one before entering the move; the attachment is required. |
| The new manager has no manager role or UKG approver setup | Open item: confirm with HRIS who requests it. Direct Reports does not grant manager roles. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Moves submitted with the approving attachment | 100% | HRIS approval review |
| Teams moved before the old manager's termination | 100% | Termination audits: no active reports on terminated managers |
| Time from request to approval | 5 business days | Created by Me / approval history |

### Open Items
- The sixth page of the guided flow (the recording shows five of six).
- Whether a new manager needs a manager role or UKG approver setup, and who requests it.
- That a regular HCM (not a super user) sees Our Workforce and this quick action.

### Related Documents
- HCM Academy course: Direct Reports (Section 5, Employee Changes)
- HCM Academy course: Change Manager / Change Assignment
- docs/Voluntary_Termination_SOP.md (terminate the manager after the move)
