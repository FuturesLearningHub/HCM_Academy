## Process Document: Add a Nonworker
**Owner:** HRIS | **Last Updated:** Dec 15, 2026 | **Review Cadence:** Annually, and whenever HRIS changes the Add a Nonworker flow, reasons, or person types

Source: the HCM step guide and screen recording "Adding Non-Workers in Oracle" (Dec 2026). The recording was made in a test environment. Confirm open items with HRIS before relying on them.

### Purpose
Give Oracle access to someone who isn't an employee and won't be paid, such as a visitor, a contractor, or some students, without putting them on payroll.

### Scope
- **Included:** nonworkers added with Our Workforce > Show More > New Person > Add a Nonworker, with the reason Add Contractor/Visitor or Add Student Non-Worker.
- **Excluded:** anyone who will be paid (hire them as an employee); pending workers (someone about to become an employee); RPO recruiters, who are added as a direct hire through Hire an Employee because they need employee access to create offers. Not every nonworker needs Oracle access; add one only if they need it.

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Decide the person needs Oracle access as a nonworker | Department HCM | Department HCM | HRIS | |
| Enter the nonworker in Add a Nonworker | Department HCM | Department HCM | | |
| Attach supporting documents and submit | Department HCM | Department HCM | | |
| Approve the transaction | To confirm | To confirm | | Department HCM |
| Set the real manager, if you turned Manager Name off | Department HCM | Department HCM | Manager | |

### Process Flow
```
Our Workforce > Quick Actions > Show More > New Person > Add a Nonworker
        |
Info to include: Comments and attachments (always), Communication info, Addresses
        |
When and why: start date, Legal Employer (The Vanderbilt University), reason,
business unit, position, Nonworker Type (usually Not Managed by HR)
        |
Personal details: name, gender, date of birth, national identifier
        |
Communication info: phone, email
        |
Addresses: search the address, Save
        |
Position override: keep or change location, working hours; Manager Name off if not you
        |
Assignment: Active - No Payroll, person type, Reporting Establishment, working hours
        |
Comments and attachments > Submit
```

### Detailed Steps

#### Step 1: Open Add a Nonworker
- **Who**: Department HCM
- **How**: On the Oracle home page, go to Our Workforce. Under Quick Actions, select Show More. Under New Person, select Add a Nonworker.
- **Output**: The Add a Nonworker guided flow

#### Step 2: Info to include
- **Who**: Department HCM
- **How**: Always turn on Comments and attachments. Turn on Communication info to add an email or phone number, and Addresses to add an address. Turn on Work relationship info or Additional assignment info only when the situation needs it, for example when the person has another assignment. Click Continue.
- **Output**: The sections the flow will show

#### Step 3: When and why
- **Who**: Department HCM
- **How**:
  1. When is the nonworker start date: the date the nonworker is supposed to start.
  2. Legal Employer: The Vanderbilt University (the only option).
  3. What's the way to add a nonworker: Add nonworker.
  4. Why are you adding a nonworker: the most applicable reason, Add Contractor/Visitor (CONT_VIST) or Add Student Non-Worker (CREATE_NW_STUDENT).
  5. Business Unit: the business unit the nonworker will be under.
  6. Position: the position the nonworker is associated with, such as a Non-Employee Affiliate position.
  7. Nonworker Type: Nonworker, Not Managed by HR, or Retiree. Most nonworkers are Not Managed by HR, but it depends on the reason.
  8. Click Continue.
- **Output**: The reason, position, and nonworker type

#### Step 4: Personal details
- **Who**: Department HCM
- **How**:
  1. The person number is generated automatically.
  2. Enter the last name and first name. Add a preferred first name or previous last name if they have one.
  3. Select the gender and enter the date of birth.
  4. Click National identifiers. Select the country and the National ID Type: Social Security number, individual taxpayer identification number, or, for some contractors, a placeholder number that usually starts with a 9 (Place Holder Number). Enter the number and click Save.
  5. Use the eye icon to view the number and the pencil icon to edit it. Click Continue.
- **Output**: The person's identity on the record

#### Step 5: Communication info and addresses
- **Who**: Department HCM
- **How**:
  1. Phone details: add a phone number if they gave you one.
  2. Email details: select the type, such as Home Email, enter the email, and click Save. Click Continue.
  3. Address: select the country and the type, such as Home Address. Start typing in Address Search and select the match. Check the preview, click Save, and click Continue.
- **Output**: Contact details on the record

#### Step 6: Position override
- **Who**: Department HCM
- **How**: Each attribute shows the value from the position. Leave the switch on to keep it from the position, or turn it off to set the assignment value yourself.
  - Location: leave it on if the position's location is where they will work. Turn it off if it is not.
  - Working Hours: if they don't reflect the person, adjust them on the Assignment page.
  - Manager Name: defaults to you, the HCM entering the person. If you are not their manager, turn it off and make that change later.
  - Click Continue.
- **Output**: The assignment values that will not follow the position

#### Step 7: Assignment
- **Who**: Department HCM
- **How**:
  1. Assignment Status: it defaults to Active - Payroll Eligible. For most nonworkers, change it to Active - No Payroll. It depends on the scenario.
  2. Person Type: the one that matches, such as Affiliate - Not Managed by HR.
  3. Reporting Establishment: The Vanderbilt University.
  4. Location: update it if needed. The other fields come from the position and can't be changed here.
  5. Working Hours and Working Hours Frequency: for example 20, Weekly.
  6. Overtime Period: nothing to enter. Click Continue.
- **Output**: An assignment that stays out of payroll

#### Step 8: Comments and attachments, then submit
- **Who**: Department HCM
- **How**: Enter a comment, such as why you are adding the person, and drag and drop any documentation. Click Submit.
- **Output**: The submitted transaction

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| The person will be paid | Not a nonworker. Hire them as an employee. Never use Active - No Payroll for someone who should be paid. |
| RPO recruiter | Add as a direct hire through Hire an Employee. |
| Student who needs access but isn't paid | Reason Add Student Non-Worker. |
| Contractor without a Social Security number | National ID Type Place Holder Number, with the number they give you (usually starts with a 9). |
| You are not their manager | Turn Manager Name off in Position override and set the manager later. |
| The person has another assignment | Turn on Work relationship info in Info to include. |
| Affiliate on campus | Needs a background check, but not an I-9. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Nonworkers set to Active - Payroll Eligible | 0 | Report on nonworker assignments by status |
| Nonworkers with the entering HCM still as manager by mistake | 0 | Review nonworker managers after approval |

### Open items
- Who approves an Add a Nonworker transaction after you submit, and whether you track it in Created by Me.
- When to choose Nonworker or Retiree as the Nonworker Type, and which person type goes with each.
- Whether the New Hire Report setting (exclude) still applies: the recording leaves Work relationship info off.
- How and when to set the real manager after you turn Manager Name off.
- Which documents to attach for a nonworker.
- When to choose Foreign Nationals 1042 (Tax exempt, No W-2) as the reporting establishment.
- Whether phone, address, and national identifier are required for every nonworker.
- Whether Vanderbilt still uses Add a Contingent Worker, and whether affiliates who won't be on campus need an I-9.

### Related Documents
- Course: Non-Workers (courses/hire-non-worker/)
- Convert a pending worker, Hire interns, I-9 and background checks by worker type
