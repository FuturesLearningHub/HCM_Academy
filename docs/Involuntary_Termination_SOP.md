## Process Document: Involuntary Termination
**Owner:** HRIS | **Last Updated:** Dec 15, 2026 | **Review Cadence:** Annually, and whenever HRIS changes the termination actions or reasons

Source: the HCM guide and screen recording "Processing Involuntary Terminations Using Oracle" (Dec 2026), recorded in the Oracle test environment. Final pay timing comes from the HCM term laws sheet. Confirm open items with HRIS before relying on them.

### Purpose
End the work relationship of an employee who is terminated involuntarily, with the right action and reason, access removed on time, and the rehire decision recorded.

### Scope
- **Included:** involuntary terminations in Terminate Employment, such as for performance, misconduct, or job abandonment.
- **Excluded:** resignations (see the voluntary termination process); reductions in force have their own process.

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Document the reason and the rehire decision | People advisor, hiring manager | People advisor | Line manager | Department HCM |
| Enter the termination in Oracle | Department HCM | Department HCM | People advisor | |
| Attach the documentation and submit | Department HCM | Department HCM | | |
| First approval | Manager | Manager | | Department HCM |
| Remaining approvals | Required approvers | HRIS | | Department HCM |
| Final pay by state, if due before the next payroll | Department HCM (off-cycle request) | Payroll | | Employee |

### Process Flow
```
Documentation from the people advisor and the hiring manager
        |
Our Workforce > Quick Actions > Show More > Employment > Terminate Employment
        |
Search the name or person number > click the name
        |
1 | 4 When and why
   Termination Notification Date; Termination Date (today if the last day is today)
   Termination Action: Involuntary Termination (it starts as Resignation)
   Termination Reason: the one that most aligns with why
        |
Continue > 2 | 4 Work relationship termination info
   Last Working Day; Revoke User Access: Immediately; Recommended for Rehire
        |
Continue > 3 | 4 Seniority dates (check) > Continue
        |
4 | 4 Comments and attachments: the documentation > Submit
        |
Manager approves > other required approvals > processed in the system
```

### Detailed Steps

#### Step 1: Get the documentation
- **Who**: Department HCM, with the people advisor and the hiring manager
- **How**: Get documentation from the people advisor and the hiring manager. For example, if someone wasn't meeting certain requirements, the documentation includes the hiring manager, the line manager, and the people advisor involved. Ask whether the person is recommended for rehire.
- **Output**: Documentation to attach, and the rehire decision

#### Step 2: Open Terminate Employment and find the employee
- **Who**: Department HCM
- **How**: On the Oracle home page, go to Our Workforce. Under Quick Actions, select Show More. Under Employment, select Terminate Employment. Search the person's name or person number, and click the name. It opens When and why.
- **Output**: The Terminate Employment flow for the employee

#### Step 3: When and why
- **Who**: Department HCM
- **How**:
  1. Enter the Termination Notification Date. If the last day is also today, leave the Termination Date as today's date.
  2. Termination Action always populates as Resignation. Change it to Involuntary Termination. Termination is still considered voluntary, so don't use it. Termination Type then shows Involuntary.
  3. Termination Reason: the reason that most aligns with why the person is being involuntarily terminated.
  4. Click Continue.
- **Output**: Action and reason recorded

#### Step 4: Work relationship termination info
- **Who**: Department HCM
- **How**:
  1. Last Working Day: today's date if their last day is today.
  2. Revoke User Access: it defaults to After termination. Select Immediately, so they no longer have access to Vanderbilt systems.
  3. Recommended for Rehire: No if the people advisor says the person is not recommended for rehire. Yes if they made no mention of it or say it's fine. Not Specified is the default.
  4. Assignment Status Post Termination shows End - Payroll Eligible.
  5. Click Continue.
- **Output**: Access, rehire, and last day recorded

#### Step 5: Seniority dates, attachments, and submit
- **Who**: Department HCM
- **How**: Check the worker seniority date and length of service for Vanderbilt University and the legal employer, then Continue. In comments and attachments, add a comment and attach the documentation. Click Submit.
- **Output**: The transaction in approval

#### Step 6: Approval
- **Who**: The manager, then the other required approvers
- **How**: The termination goes to the manager, then through all the necessary approvals, then it is processed in the system. Track it in Created by Me. After approval, confirm it in Employment Info on its effective date.
- **Output**: The employee is terminated in Oracle

### Termination Action list
| Action | Use |
|--------|-----|
| Involuntary Termination | This process. Termination Type shows Involuntary. |
| Resignation | The default. Change it. |
| Termination | Still considered voluntary. Don't use it for an involuntary termination. |
| Death, Retirement | Other processes. |

### Termination Reason list (test environment)
During Orientation; End At-Will Administrator Appointment; End of Time-Limited Funding; Ineligible to Work; Job Abandonment; Misconduct; Performance; Reduction in Force; Unable to Return from Leave; Vaccine Requirement Non-Compliant.

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| Termination Action still shows Resignation or Termination | Change it to Involuntary Termination before you continue. |
| Last day is today | Termination Date and Last Working Day are today. Revoke User Access: Immediately. |
| People advisor says not recommended for rehire | Recommended for Rehire: No. |
| No mention of rehire, or the people advisor says it's fine | Recommended for Rehire: Yes. |
| Final pay due before the next regular payroll | Check the state table and submit an off-cycle request with the employee's state. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Involuntary terminations entered as Resignation or Termination | 0 | Report on Termination Action and Type |
| Involuntary terminations without attached documentation | 0 | HRIS returns for missing documentation |

### Open items
- Whether the people advisor is the same contact the earlier course called the PCB consultant.
- The fourth guided-flow section: the guide says comments and attachments, but the recording ends on Seniority dates.
- The approval route after the manager (the earlier course said the business unit entity approver, then HRIS).
- Who goes in Recommendation Authorized By (left blank in the recording).
- Whether the Termination Date defaults to the notification date.
- Revoke User Access and Last Working Day when the last day is not today.
- Misconduct shows the action reason code SEP_VOL_MISCONDUCT, a voluntary code, in the test environment.

### Related Documents
- Course: Involuntary termination (courses/involuntary-termination/)
- Voluntary termination, Reduction in force, Off-cycle payment or watch list item
