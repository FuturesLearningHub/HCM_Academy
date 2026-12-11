# Process Document: Add a Document Record in Oracle HCM

**Owner:** HRIS | **Last Updated:** Dec 11, 2026 | **Review Cadence:** Annually, and after any Oracle quarterly update to Document Records

Source: the HCM recording "Add a Document Record in Oracle" (9 steps, Vanderbilt's Oracle test environment), checked against the HCM Academy course *Add a document record* (Section 7, Costing, Records, & Reporting; module Document Records & Audit Requirements). Answers from the course owner on Dec 11, 2026 are marked **(confirmed)**.

### Purpose
File a final, signed document on the employee's personnel record in Oracle, with the right type, name, and dates, so it can be found later and supports audits.

### Scope
- **Included:** documents HCMs file as document records: employment agreements, written and final discipline letters, PIP documents, reclassification and compensation letters, and resignation letters or emails.
- **Excluded:** leave and accommodation records, including New York Unpaid Sick Leave, Prenatal Leave, and Paid Family Leave documentation. They are stored outside Oracle Document Records **(confirmed)**. Medical or protected health information never goes in Oracle.
- **Also excluded:** a compensation letter for a change you submit on the assignment. Load it in that transaction's Document Records section instead: it uploads to the employee's document records once the transaction is approved **(confirmed)**.

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| Provide the final signed document | Line manager or sender | Line manager | Employee | HCM |
| Choose the document type | HCM | HCM | HR Consultant | |
| Enter and submit the document record | HCM | HCM | | |
| Keep the type list and naming conventions current | HRIS | HRIS | People, Culture, and Belonging (PCB) | HCMs |

### Process Flow
```
Final signed document saved to your computer (download it from email first)
        |
        v
HCM: Our Workforce > Show More > Document Records > Document Records
        |  search name / business title / work email / person number -> select
        v
Employee's Document Records list -> Add
        |
        v
New Document Record
   Document Type: search, select (e.g. Resignation Notice: Employment / Termination)
   Read the Description -> naming convention (Resignation Notice MM.DD.YY)
   Name (Required) -> Issued On (Required for this type)
   From Date / To Date only when the type calls for them
   Issuing Comments optional; Context Value blank
   Attachments: drag and drop or select the file
        |
        v
Submit -> record saved (no approval)
        |
        v
HCM: check the new record in the employee's Document Records list
```

### Detailed Steps

#### Step 1: Save the final signed copy
- **Who:** HCM.
- **How:** Save the final, signed document to your computer. If it came by email, download it first: dragging a file straight from an email into Oracle can give an error.
- **Output:** The file, ready to upload.

#### Step 2: Open Document Records and select the employee
- **Who:** HCM.
- **How:** Home page > Our Workforce > Quick Actions > Show More > Document Records > Document Records. Search by name, business title, work email, or person number. Select the person.
- **Output:** The employee's Document Records page.

#### Step 3: Check what's on file, then Add
- **How:** Review the documents already on file (if there are none, the page says it couldn't find any matching document record). Select Add.
- **Output:** A New Document Record.

#### Step 4: Document Type
- **How:** Open the Document Type list and type part of the name to narrow it. For a resignation: Resignation Notice (Country All Countries, Category Employment, Subcategory Termination). See the type table in the course.

#### Step 5: Read the Description
- **How:** Many types show a Description with what the type is for and its naming convention. Resignation Notice: "Resignation Notice MM.DD.YY".

#### Step 6: Name
- **How:** Follow the naming convention exactly. Example: Resignation Notice 12.10.26.

#### Step 7: Issued On
- **How:** The date the document was presented, or for a resignation, the day the employee gave notice. Required fields depend on the type: for a Resignation Notice, Name and Issued On.

#### Step 8: From Date and To Date
- **How:** Only when the type calls for them: discipline (To Date 12 months after the From Date), PACP (end of the plan), interim or time-limited pay, and reviews (the period reviewed). Blank for a Resignation Notice.

#### Step 9: Issuing Comments and Context Value
- **How:** Issuing Comments are optional. Leave Context Value blank.

#### Step 10: Attach the file
- **How:** Drag the file into Drag and Drop, or select it to choose the file. Check that it shows under Attachments. Upload only the signed final version.

#### Step 11: Submit
- **How:** Select Submit. Document records don't go through approval **(confirmed)**.
- **Output:** The record is saved.

#### Step 12: Verify
- **How:** Check that the new record shows in the employee's Document Records list with its type and name.

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| The file came by email | Download it first, then upload it. Dragging it from the email can give an error. |
| Not sure which type to use | Ask your HR Consultant. |
| Leave or accommodation document | Don't upload it to Oracle. It is stored elsewhere. |
| Compensation letter for a change you are submitting | Load it in the transaction's Document Records section instead of a separate record. |
| Document is a draft or unsigned | Wait for the final signed copy. |
| The type has no Description | Use the names in the course's type table, and ask your HR Consultant if the type isn't listed. |
| Employee has more than one assignment | Check the business title in the search results before you select the person. |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Document records named to the type's convention | 100% | Document Records audit by type |
| Resignations with a Resignation Notice on file | 100% | Terminations with action Resignation vs. Resignation Notice records |
| Leave or medical documents in Oracle Document Records | 0 | Document Records audit |

### Open Items (to confirm with HRIS)
- The Description and naming convention for each type in the course table. Only Resignation Notice was shown in the recording.
- Which fields each type marks Required.
- The document type for employment agreements.
- The recording was made in the TESTING environment (green header). Production screens may differ slightly.

### Related Documents
- HCM Academy course: Add a document record (`courses/add-document-record/`)
- HCM Academy course: What to attach (`courses/what-to-attach/`)
- HCM Academy course: Voluntary termination (`courses/voluntary-termination/`)
- Module: Document Records & Audit Requirements (`modules/document-records/`)
- Oracle: Overview of Document Records
