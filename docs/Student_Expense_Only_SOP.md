## Process Document: Create a Student Expense Only Work Relationship
**Owner:** HRIS | **Last Updated:** Dec 15, 2026 | **Review Cadence:** Annually, and whenever HRIS or Payroll changes the Student Expense Only setup

Source: the HCM step guide and screen recording "Creating Work Relationships for Student Expense Only" (Dec 2026). Confirm open items with HRIS before relying on them.

### Purpose
Set up a student in Oracle so they can be reimbursed for expenses through an expense report. The work relationship uses the Student Expense Only position. Oracle sees the student as an employee when they create the expense, but the assignment is Active - No Payroll, so it pays nothing.

### Scope
- **Included:** students who need expense reimbursement and have no active employment work relationship with the University.
- **Excluded:** students with an active employment work relationship; students paid for work (use the Student Workers setup, which needs an I-9); stipends (use Service Free Stipend).

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Confirm the student qualifies and collect receipt, address, and dates | Department HCM | Department HCM | Student | |
| Create the work relationship | Department HCM | Department HCM | FUM (expense account) | |
| Attach the student's details and submit | Department HCM | Department HCM | | |
| Approve | Chief Business Officer | Chief Business Officer | | Department HCM |
| Tell the student how to submit an expense report | Department HCM | Department HCM | | Student |

### Process Flow
```
Our Workforce > Quick Actions > Employment Info > search, select the student
        |
More Actions (three dots) > Create Work Relationship
        |
Info to include: nothing > Continue
        |
When and why: Worker Type Employee
              Start date = receipt or invoice date (no more than 90 days back)
              Legal Employer The Vanderbilt University (default)
              Add Employee Work Relationship, reason Hire - Non-Employment Status
              Business Unit, Position Student Expense Only > Continue
        |
Names, Biographical info, National identifiers: Continue
        |
Addresses: domestic US address (department's address if none) > Continue
        |
Position override: no changes > Continue
        |
Assignment: Active - No Payroll, Person Type Affiliate,
            Reporting Establishment The Vanderbilt University,
            Assignment Category Affiliated Individual with no employment relationship,
            Salaried, Working with Minors No,
            Default Expense Account (account 6115) > Continue
        |
Managers: line manager defaults to the FUM > Continue
        |
Work relationship info: New Hire Status Excluded from the new hire report > Continue
        |
Comments and attachments: student's screenshots > Submit
        |
Chief Business Officer approves (a day or two) > approval notification
        |
Tell the student how to submit an expense report
```

### Detailed Steps

#### Step 1: Find the student and start the work relationship
- **Who**: Department HCM
- **How**: On the Oracle home page, go to Our Workforce. Under Quick Actions, select Employment Info, search for the student, and select them. In the Employment Info overview, click the three dots next to Change Assignment (More Actions) and select Create Work Relationship. On Info to include, leave every option off and click Continue.
- **Output**: The When and why section

#### Step 2: When and why
- **Who**: Department HCM
- **How**:
  1. Worker Type: Employee. Oracle then recognizes the student as an employee when they create the expense.
  2. Start date: the date on the receipt or invoice. Entries should not go back more than 90 days.
  3. Legal Employer: defaults to The Vanderbilt University.
  4. What's the way to create the work relationship?: Add Employee Work Relationship.
  5. Why are you adding a work relationship?: Hire - Non-Employment Status.
  6. Business Unit: the unit that corresponds to the work the student completed.
  7. Position: Student Expense Only. Click Continue.
- **Output**: The work relationship details

#### Step 3: Person sections
- **Who**: Department HCM
- **How**: Names, Biographical info, and National identifiers show the student's record. Change nothing; click Continue through each. Addresses: the address must be a domestic US address; the country defaults to United States. If you don't have the student's address on hand, enter the department's address. Position override: no changes; click Continue.
- **Output**: The Assignment section

#### Step 4: Assignment
- **Who**: Department HCM
- **How**:
  1. Assignment Status: Active - No Payroll.
  2. Person Type: Affiliate.
  3. Reporting Establishment: The Vanderbilt University.
  4. Assignment Category: Affiliated Individual with no employment relationship.
  5. Hourly Paid or Salaried (required): Salaried. It cuts down on the chance of conflicts with payroll.
  6. Working with Minors: No.
  7. Default Expense Account: required so payroll can submit an expense report. Click the three dots, then Search for combination. Search the financial unit of the program, then the department and function codes. HCMs can use account 6115, other supplies (for example 300.10.30500.6115.071.000.000.STU.0). Highlight the combination and click Apply. Click Continue.
- **Output**: The assignment set up for reimbursement only

#### Step 5: Managers and work relationship info
- **Who**: Department HCM
- **How**: Managers: the line manager defaults to the FUM for the financial unit; click Continue. Work relationship info: update only New Hire Status to Excluded from the new hire report; click Continue.
- **Output**: The Comments and attachments section

#### Step 6: Attach and submit
- **Who**: Department HCM
- **How**: Add any screenshots from the student that show their address, the timeframe, or other details, so the approver can verify the request. Click Submit.
- **Output**: The request routed to the Chief Business Officer

#### Step 7: Approval and the expense report
- **Who**: Chief Business Officer, then Department HCM
- **How**: Approval can take a day or two. You get an approval notification once the relationship is established. Then connect with the student and tell them how to submit an expense report.
- **Output**: The student can submit an expense report

### Field values
| Field | Value |
|-------|-------|
| Worker Type | Employee |
| Start date | The receipt or invoice date, no more than 90 days back |
| Legal Employer | The Vanderbilt University (default) |
| Way | Add Employee Work Relationship |
| Reason | Hire - Non-Employment Status |
| Position | Student Expense Only |
| Address | Domestic US; the department's address if none on hand |
| Assignment Status | Active - No Payroll |
| Person Type | Affiliate |
| Reporting Establishment | The Vanderbilt University |
| Assignment Category | Affiliated Individual with no employment relationship |
| Hourly Paid or Salaried | Salaried |
| Working with Minors | No |
| Default Expense Account | The program's combination, account 6115 (other supplies) |
| New Hire Status | Excluded from the new hire report |

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| Student has an active employment work relationship | Do not use this process. Confirm the route with HRIS. |
| Student is paid for work | Use the Student Workers setup with an I-9. |
| No student address on hand | Enter the department's address. |
| Receipt older than 90 days | Not recommended. Confirm with HRIS before you enter it. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Requests returned for missing details or attachments | 0 | Chief Business Officer returns |
| Records missing a Default Expense Account | 0 | Expense reports payroll cannot submit |

### Open items
- Whether the business unit is the unit that reimburses the expense (the guide says the unit that corresponds to the work the student completed).
- Whether 90 days back is a hard limit or a recommendation.
- Whether account 6115 is the only account HCMs should use, and which function to pick (the recording used STU).
- What to do for a student who already has an active employment work relationship.
- Whether the work relationship needs an end date, or is ended after the reimbursement.
- Whether a student with no Social Security number can be set up, and how.
- Whether the Chief Business Officer is the only approver.

### Related Documents
- Course: Student Expense Only (courses/student-expense-only/)
- Student hiring process and requirements, Student Workers, Add a Work Relationship or add an Assignment?
