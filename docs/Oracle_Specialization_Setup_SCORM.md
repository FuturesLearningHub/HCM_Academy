## Setup Guide: HCM Academy Specialization in Oracle Learning (SCORM)
**Owner:** HCM Academy (Learning Administrator) | **Last Updated:** Dec 23, 2026 | **Review Cadence:** Each time the SCORM files are rebuilt

### Purpose
Set up HCM Academy in Oracle Learning as one Specialization built from SCORM files. Learners enroll once. Oracle tracks each course, the pre-assessment and the post-assessment. Leaders report on completion and scores from Oracle.

This guide replaces the video-plus-web-link setup in docs/Oracle_Specialization_Build.md. Each course is now one SCORM file that holds the course page, the job aid and the knowledge check, and it plays the video from Vimeo. Nothing needs to be uploaded to Oracle except the SCORM files.

### How it fits together
```
Specialization: HCM Academy
  Section 0: Pre-Assessment        1 course   (SCORM, not graded)
  Section 1: HCM Foundations       6 courses  (SCORM, one per course)
  Section 2: Hiring & Position Management        9 courses
  Section 3: Special Employee Populations       15 courses
  Section 4: Payroll & Compensation              5 courses
  Section 5: Employee Changes                   10 courses
  Section 6: Leave Administration                7 courses
  Section 7: Costing, Records, & Reporting       7 courses
  Section 8: Post-Assessment       1 course   (SCORM, 80% to pass)
```
61 courses in Oracle: the 59 lessons (466 minutes, about 7 hours 45 minutes) plus the two assessments. Pictures of the whole setup are in docs/architecture/. Every link, code and file is in docs/HCM_Academy_Oracle_Setup.xlsx.

### What changed since the Dec 18 list
Every SCORM file was rebuilt on Dec 23, so load a new version of each one. Files are now named by course code. These courses also need a change in Oracle; put every section's courses in the order of the tables below.

<!-- CHANGES:START (tools/build_oracle_setup.py) -->
| Code | Course | What to do in Oracle |
|---|---|---|
| HCMA-ORA-01-02 | VU Payroll Calendar | Renamed (was: The Shared Administrative Calendar) |
| HCMA-ORA-02-10 | Hire a staff member | Renamed (was: Staff); Place in section 10 to 3 |
| HCMA-ORA-03-13 | Union Workers | Renamed (was: Hiring union employees) |
| HCMA-ORA-02-08 | Executive and external search | Moved from Section 2 to Section 3 (keeps its code) |
| HCMA-ORA-04-05 | Payroll cadence | New course: create it and add it to the section |
| HCMA-ORA-06-07 | Benefits and PTO Eligibility | New course: create it and add it to the section |
<!-- CHANGES:END -->

### Tell learners how to enroll
Share the video **How to enroll in HCM Academy**: https://vimeo.com/1257655216/e35eb44fab. The same steps with pictures are at https://hcmacademy-two.vercel.app/enroll/. Put the link in the launch email and in the Specialization's description. Compare it with your live Oracle first (see Open items).

Each course in Oracle has one self-paced offering whose only activity is that course's SCORM file.

### What each SCORM file tells Oracle
| File | Complete when | Also sends |
|---|---|---|
| A course (59 files) | The learner answers every knowledge-check question right. The status is Completed. | Progress, session time, where the learner stopped |
| Pre-Assessment | The learner submits it. It is not graded. | The score (raw 0 to 100 and scaled 0 to 1), each answer as an interaction |
| Post-Assessment | The learner submits it. Passed at 80% (28 of 35), otherwise Failed. | The score, the pre-assessment score, each answer as an interaction, the attempts used |

The post-assessment allows one retake. A second failure closes it and flags the manager notification. That is set up in the completion report job aid, Part 6.

### Before you start
- **Build it in the test environment first**, then repeat it in production.
- **Menu names may differ.** These steps follow standard Oracle Learning (Redwood). If Vanderbilt's Oracle uses different labels, use the closest match and add it to the Open items table.
- **Role:** you need the Learning Administrator role, or Learning Specialist with catalog rights.
- **The files:** they are in `~/Downloads/HCM_Academy_SCORM/` on the build computer:
  - `Oracle_Upload_SCORM_2004/`: the 61 files to load, in one folder
  - `courses/<section folder>/`: the same course files by section, with the 1.2 versions
  - `assessments/`: the pre- and post-assessment
- **Use these files only:** use the per-course files and the two assessment files. Do **not** also load the whole-academy file (`HCM_Academy_SCORM_2004.zip`) or the section files (`sections/`). Those are for other LMSs, and they would count the same courses twice.
- **SCORM version:** use the **SCORM 2004** files. They report completion and pass or fail separately, and they report progress. Use the 1.2 files only if a test in Oracle shows 2004 does not work.
- **Edition label:** the files are labelled "V.02 draft" in their titles. Rebuild them with the final edition label before the production load (see Step 7).
- **Vimeo:** confirm the course videos play inside Oracle. If the Vimeo videos are limited to certain websites, add the Oracle Learning content domain to the allowed list in Vimeo.

---

### Step 1: Decide the settings (one time)
| Setting | Value |
|---|---|
| Specialization title | HCM Academy |
| Short description | Everything an HCM at Vanderbilt does, in 59 short courses: the role, Oracle HCM, UKG, and the rules behind each transaction. Each course has a narrated video, the steps, a job aid, and a check. |
| Audience | HCMs and HR partners who enter transactions in Oracle HCM (confirm the audience rule with HRIS) |
| Assignment | Recommended (self-enroll) at launch. Required for new HCMs, with a due date (for example, 90 days after the role starts). |
| Section order | Section 0 first. Sections 1 to 7 in any order (Section 1 recommended first). Section 8 last. |
| Section completion rule | Complete all courses in the section |
| Specialization completion rule | Complete all sections |
| Course code | The Code column below. Oracle assigns its own course number, so put the code in each course's **Keywords**. The completion report filters on it. |

**About the codes.** Each code is HCMA-ORA, then the section, then the course's place in that section (HCMA-ORA-03-06 is Section 3, course 6). Once a course is in Oracle, its code never changes. A course added later takes the next free number in its section, and the file name carries the code. A course that moves keeps its code: HCMA-ORA-02-08 (Executive and external search) is now in Section 3.

### Step 2: Load the SCORM content (61 times)
For each row in the course tables, and for the two assessments:
1. Go to Navigator > My Client Groups > Learning > Learning Content (or Content Library) > Create > SCORM.
2. **Title:** the course title from the table.
3. **Upload:** the SCORM 2004 file from the File column (in `courses/<section folder>/` or `assessments/`).
4. **Settings**, if Oracle offers them:
   - **Completion:** let the content set the status (do not mark complete on launch).
   - **Relaunch:** resume the same attempt, keeping the learner's saved data. A setting that starts a new attempt on each launch resets progress, and it resets the post-assessment's retake count.
   - **Window:** a new window, or the largest size offered. The course page needs about 1000 pixels of width.
5. Save and activate.

If HCM Data Loader is available, ask HRIS whether these can be bulk loaded. The tables below have every value it needs.

### Step 3: Create the courses (61 times)
For each course:
1. Go to Navigator > My Client Groups > Learning > Courses > Create.
2. Fill in the course:
   - **Title:** the course title.
   - **Short description:** the course's "What you'll learn" line from its HCM Academy page.
   - **Keywords:** the code, the module name, and "HCM Academy".
   - **Expected effort:** the Minutes column.
   - **Status:** Active.
3. **Offerings > Create:**
   - Type: Self-paced.
   - Title: the course title.
   - Start date: today, with no end date.
   - Language: English.
   - No capacity limit and no approval.
4. **Activities:** add the course's SCORM content as the only activity, required. Set completion to "All required activities".
5. Save and activate the offering, then save the course.

### Step 4: Create the Specialization
1. Go to Navigator > My Client Groups > Learning > Specializations > Create.
2. **Basic details:** the title and short description from Step 1. Status: Active. Start date: the launch date, with no end date.
3. **Sections:** add Sections 0 to 8 with the names and descriptions in the course list. Set each section's rule to Complete all.
4. **Order:** if Oracle allows it, make Section 8 available only after Sections 1 to 7 are complete. If not, the post-assessment still works on its own.
5. **Courses:** add the courses to each section in the order of the tables.
6. **Completion rule:** Complete all sections.
7. Save. Keep the Specialization unpublished (hidden from the catalog) until Step 6.

### Step 5: Access and assignment
1. On the Specialization, open Access (or Access Groups):
   - **Who:** the HCM audience from Step 1, as a rule (for example, by role, or by a learner group HRIS maintains).
   - **What they can do:** self-enroll (Recommended).
2. **For new HCMs:** go to Navigator > My Client Groups > Learning > Learning Assignments > Create > Required.
   - Item: HCM Academy.
   - Learners: the new-HCM rule.
   - Due date: the number of days from Step 1.
   - Turn on the default reminders.
3. Do not assign courses one by one. Assigning the Specialization enrolls learners in all its courses.

### Step 6: Test, then publish
Use three test learner accounts (A, B and C).

1. **Learner A, one course:**
   1. Enroll in the Specialization and open one course.
   2. Confirm the video plays, then close the course halfway.
   3. Relaunch it. It should open where A stopped.
   4. Answer the knowledge check with every answer right.
   5. Confirm Oracle shows the course Completed, the section counts it, and the progress bar moves.
2. **Learner A, the pre-assessment:** take it. Confirm Oracle shows it Completed, with a score.
3. **Learner B, a pass:** take the post-assessment and score 80% or higher. Confirm Oracle shows Passed and the score.
4. **Learner C, two failures:**
   1. Take the post-assessment and score below 80%.
   2. Confirm Oracle shows Failed and the score, and that a retake is offered.
   3. Fail again, relaunch, and confirm the assessment stays closed.
   4. Note where Oracle shows the attempt comment and the final-attempts objective (completion report job aid, Part 6).
5. **Reporting:** run the completion report (Step 8) and confirm A, B and C appear with the right results.

**Then publish:**
1. Publish the Specialization (make it visible in the catalog).
2. Repeat Steps 2 to 5 in production with the final files.
3. Run the report again to confirm it works in production.

### Step 7: Keep it current
| When | What to do in Oracle |
|---|---|
| A course page, job aid or video changes | Rebuild the files (`COURSES=<section number> python3 tools/build_scorm.py`), then upload that course's new file as a new version of its SCORM content. The course, the offering and completions already earned stay as they are. Test one course first to see how Oracle treats learners in progress on a new version. |
| A new course is added | Load its content and create its course (Steps 2 and 3), give it the next free code in its section, and add it to the section. First check, in the test environment, how Oracle treats learners who already finished that section. If it reopens their completion, put new courses in a separate "New this quarter" section with the rule "Complete 0 of N" until the next yearly version. |
| A course is retired | Set the course to Inactive and remove it from its section. Completions already earned stay on the learner's record. |
| The assessments change | Rebuild with `ASSESS=1 python3 tools/build_scorm.py` and upload new versions. Do this between cohorts: a new version can reset a learner's attempts. |
| The final edition | Set EDITION in tools/governance.py, rebuild all the files, and load those in production. |

### Step 8: Reporting
- **Which report to use:** the completion report job aid (docs/Oracle_Specialization_Completion_Report_JobAid.md) builds the OTBI report "HCM Academy Results" from **Learning - Learning Enrollment and Completion Real Time**. Filter on Keywords containing HCMA-ORA.
- **The section in the code:** the two digits after HCMA-ORA- are the section (HCMA-ORA-03-xx is Section 3). One exception: HCMA-ORA-02-08 is in Section 3.
- **Scores and growth:** HCMA-ORA-PRE and HCMA-ORA-POST hold each learner's scores. The post-assessment's record also carries the pre score.
- **Leader dashboard:** export the report and open it on the HCM Academy completion dashboard (/completion/admin/).
- **Daily delivery:** docs/HCM_Academy_Engagement_Report_Delivery.md sets up a 9 AM email of the report, which Power Automate saves to the HCM SharePoint site.
- **More detail:** the answers, session time and attempts are stored in Oracle's SCORM tracking data. Whether OTBI can report them is still an open item. If it can't, HRIS can build a BI Publisher report.

---

### Course list
Section names and descriptions for Step 4. File names are the SCORM 2004 files; the 1.2 files have the same names ending in _SCORM_1.2.zip.

<!-- COURSES:START (tools/build_oracle_setup.py) -->
#### Section 0: Pre-Assessment
What you know before you start. Not graded: your results show the sections to focus on.

| Code | Course title | Minutes | Completes when | File (in assessments/) |
|---|---|---|---|---|
| HCMA-ORA-PRE | HCM Academy Pre-Assessment | 5 | Submitted (21 questions, 3 per section, not graded) | HCM_Academy_00_Pre-Assessment_SCORM_2004.zip |

#### Section 1: HCM Foundations
What the HCM role is, the Oracle HCM basics every HCM needs first, and the compliance rules that apply to every record.

| Code | Course title | Module | Minutes | File (in courses/01_HCM_Foundations/) |
|---|---|---|---|---|
| HCMA-ORA-01-01 | What is an HCM? | The HCM Role | 10 | HCM_Academy_01-01_what-is-an-hcm_SCORM_2004.zip |
| HCMA-ORA-01-02 | VU Payroll Calendar | The HCM Role | 5 | HCM_Academy_01-02_shared-calendar_SCORM_2004.zip |
| HCMA-ORA-01-03 | Oracle HCM structure and data integrity | Oracle Foundations & Data Integrity | 10 | HCM_Academy_01-03_hcm-structure_SCORM_2004.zip |
| HCMA-ORA-01-04 | Working in Oracle HCM: find a person, read the record, track approvals | Oracle Foundations & Data Integrity | 9 | HCM_Academy_01-04_quick-actions-person-info_SCORM_2004.zip |
| HCMA-ORA-01-05 | FERPA Tutorial for Staff | Compliance & Worker Classification | 6 | HCM_Academy_01-05_ferpa-for-staff_SCORM_2004.zip |
| HCMA-ORA-01-06 | Worker types, classification, and required checks | Compliance & Worker Classification | 10 | HCM_Academy_01-06_i9-background-by-worker-type_SCORM_2004.zip |

#### Section 2: Hiring & Position Management
Everything that fills a role: job architecture, the compensation memo, the position, the requisition, background checks, and the hire.

| Code | Course title | Module | Minutes | File (in courses/02_Hiring_Position_Management/) |
|---|---|---|---|---|
| HCMA-ORA-02-01 | Job Architecture overview, Part 1: How talent is organized and how it impacts recruiting decisions | Job Architecture & Position Foundations | 4 | HCM_Academy_02-01_job-architecture_SCORM_2004.zip |
| HCMA-ORA-02-02 | Job Architecture overview, Part 2: How our job architecture is set up in Oracle | Job Architecture & Position Foundations | 4 | HCM_Academy_02-02_job-architecture-oracle_SCORM_2004.zip |
| HCMA-ORA-02-10 | Hire a staff member | Position Management | 6 | HCM_Academy_02-10_hire-staff_SCORM_2004.zip |
| HCMA-ORA-02-03 | Compensation Management: Getting the Compensation Memo | Position Management | 4 | HCM_Academy_02-03_compensation-memo_SCORM_2004.zip |
| HCMA-ORA-02-04 | Create a position | Position Management | 11 | HCM_Academy_02-04_create-position_SCORM_2004.zip |
| HCMA-ORA-02-05 | Update a position | Position Management | 6 | HCM_Academy_02-05_update-position_SCORM_2004.zip |
| HCMA-ORA-02-06 | Create a requisition | Recruiting & Hiring Setup | 11 | HCM_Academy_02-06_create-requisition_SCORM_2004.zip |
| HCMA-ORA-02-07 | Background checks | Recruiting & Hiring Setup | 4 | HCM_Academy_02-07_background-checks_SCORM_2004.zip |
| HCMA-ORA-02-09 | Convert a pending worker | Hire & Rehire Employees | 10 | HCM_Academy_02-09_convert-pending-worker_SCORM_2004.zip |

#### Section 3: Special Employee Populations
Students, faculty and academic appointments, non-workers, interns, union workers, people with more than one assignment, and executive and external searches.

| Code | Course title | Module | Minutes | File (in courses/03_Special_Employee_Populations/) |
|---|---|---|---|---|
| HCMA-ORA-03-01 | Student hiring process and requirements | Student Employment | 5 | HCM_Academy_03-01_student-hiring-process_SCORM_2004.zip |
| HCMA-ORA-03-02 | Student Workers | Student Employment | 6 | HCM_Academy_03-02_student-workers_SCORM_2004.zip |
| HCMA-ORA-03-03 | Student Expense Only | Student Employment | 8 | HCM_Academy_03-03_student-expense-only_SCORM_2004.zip |
| HCMA-ORA-03-04 | Service Free Stipend | Student Employment | 10 | HCM_Academy_03-04_service-free-stipend_SCORM_2004.zip |
| HCMA-ORA-03-05 | Create a position for a faculty member | Faculty & Academic Appointments | 10 | HCM_Academy_03-05_create-position-faculty_SCORM_2004.zip |
| HCMA-ORA-03-06 | Hire a faculty member | Faculty & Academic Appointments | 14 | HCM_Academy_03-06_hire-faculty_SCORM_2004.zip |
| HCMA-ORA-03-07 | Early faculty hire | Faculty & Academic Appointments | 9 | HCM_Academy_03-07_early-faculty-hire_SCORM_2004.zip |
| HCMA-ORA-03-08 | FERDC | Faculty & Academic Appointments | 8 | HCM_Academy_03-08_ferdc_SCORM_2004.zip |
| HCMA-ORA-03-09 | Emeritus update | Faculty & Academic Appointments | 6 | HCM_Academy_03-09_emeritus_SCORM_2004.zip |
| HCMA-ORA-03-10 | Student and faculty assignment changes | Faculty & Academic Appointments | 6 | HCM_Academy_03-10_student-faculty-changes_SCORM_2004.zip |
| HCMA-ORA-03-11 | Non-Workers | Non-Workers, Interns, & Special Worker Types | 8 | HCM_Academy_03-11_hire-non-worker_SCORM_2004.zip |
| HCMA-ORA-03-12 | Interns (Paid and Unpaid) | Non-Workers, Interns, & Special Worker Types | 10 | HCM_Academy_03-12_hire-interns_SCORM_2004.zip |
| HCMA-ORA-03-13 | Union Workers | Non-Workers, Interns, & Special Worker Types | 8 | HCM_Academy_03-13_union-employees_SCORM_2004.zip |
| HCMA-ORA-03-14 | Add Assignment, or add a work relationship? | Multiple Assignments & Work Relationships | 10 | HCM_Academy_03-14_add-assignment_SCORM_2004.zip |
| HCMA-ORA-02-08 | Executive and external search | External & Executive Search | 8 | HCM_Academy_02-08_executive-search_SCORM_2004.zip |

#### Section 4: Payroll & Compensation
Your part in payroll: the payroll calendar and cutoffs, UKG time cards, and off-cycle and watch list requests. Then individual compensation: one-time payments, supplements, and grossed-up payments.

| Code | Course title | Module | Minutes | File (in courses/04_Payroll_Compensation/) |
|---|---|---|---|---|
| HCMA-ORA-04-01 | Payroll essentials: your role, pay rules, and common errors | Payroll & Timekeeping Fundamentals | 15 | HCM_Academy_04-01_hcm-role-in-payroll_SCORM_2004.zip |
| HCMA-ORA-04-02 | UKG time cards: the weekly check, edits, and time off | Payroll & Timekeeping Fundamentals | 13 | HCM_Academy_04-02_ukg-time-cards_SCORM_2004.zip |
| HCMA-ORA-04-05 | Payroll cadence | Payroll & Timekeeping Fundamentals | 7 | HCM_Academy_04-05_payroll-cadence-by-state_SCORM_2004.zip |
| HCMA-ORA-04-04 | Request an off-cycle payment or a watch list item | Payroll & Timekeeping Fundamentals | 9 | HCM_Academy_04-04_off-cycle-payment_SCORM_2004.zip |
| HCMA-ORA-04-03 | Add additional compensation | Individual Compensation | 12 | HCM_Academy_04-03_additional-compensation_SCORM_2004.zip |

#### Section 5: Employee Changes
Changing an assignment, hours, salary, or manager; promotions and transfers; and separations and offboarding.

| Code | Course title | Module | Minutes | File (in courses/05_Employee_Changes/) |
|---|---|---|---|---|
| HCMA-ORA-05-01 | Change Assignment | Assignment Management | 8 | HCM_Academy_05-01_change-assignment_SCORM_2004.zip |
| HCMA-ORA-05-02 | Change Working Hours | Assignment Management | 6 | HCM_Academy_05-02_change-working-hours_SCORM_2004.zip |
| HCMA-ORA-05-03 | Direct Reports | Assignment Management | 7 | HCM_Academy_05-03_direct-reports_SCORM_2004.zip |
| HCMA-ORA-05-04 | Change salary | Promotions, Transfers, & Salary Changes | 8 | HCM_Academy_05-04_change-salary_SCORM_2004.zip |
| HCMA-ORA-05-05 | Transfers and promotions: email PEBC for clearance | Promotions, Transfers, & Salary Changes | 3 | HCM_Academy_05-05_promotions-transfers_SCORM_2004.zip |
| HCMA-ORA-05-06 | Voluntary termination | Separations & Offboarding | 8 | HCM_Academy_05-06_voluntary-termination_SCORM_2004.zip |
| HCMA-ORA-05-07 | Involuntary termination (misconduct) | Separations & Offboarding | 7 | HCM_Academy_05-07_involuntary-termination_SCORM_2004.zip |
| HCMA-ORA-05-08 | Reduction in force (RIF) | Separations & Offboarding | 7 | HCM_Academy_05-08_reduction-in-force_SCORM_2004.zip |
| HCMA-ORA-05-09 | End an assignment or terminate employment, including multiple assignments | Separations & Offboarding | 8 | HCM_Academy_05-09_end-assignment-vs-terminate_SCORM_2004.zip |
| HCMA-ORA-05-10 | Offboarding process requirements | Separations & Offboarding | 6 | HCM_Academy_05-10_offboarding-requirements_SCORM_2004.zip |

#### Section 6: Leave Administration
Who is eligible for benefits and PTO, recording time away and leaves of absence in Oracle, and how FLSA status changes the way a leave is processed.

| Code | Course title | Module | Minutes | File (in courses/06_Leave_Administration/) |
|---|---|---|---|---|
| HCMA-ORA-06-07 | Benefits and PTO Eligibility | Benefits & PTO Eligibility | 4 | HCM_Academy_06-07_benefits-pto-eligibility_SCORM_2004.zip |
| HCMA-ORA-06-01 | Leave status updates | Leave Administration Fundamentals | 6 | HCM_Academy_06-01_leave-status-updates_SCORM_2004.zip |
| HCMA-ORA-06-02 | Absence administration workflows within Oracle | Leave Administration Fundamentals | 6 | HCM_Academy_06-02_leave-workflows_SCORM_2004.zip |
| HCMA-ORA-06-03 | Entering and managing FMLA absences (continuous vs. intermittent) | Leave Administration Fundamentals | 7 | HCM_Academy_06-03_fmla-tmla-transactions_SCORM_2004.zip |
| HCMA-ORA-06-04 | Managing employee absence records in Oracle | Managing Employee Absence Records | 8 | HCM_Academy_06-04_absence-records_SCORM_2004.zip |
| HCMA-ORA-06-05 | Managing Non-Exempt Employee Leave and Payroll in UKG and Oracle | Leave Processing by Employee Type | 8 | HCM_Academy_06-05_non-exempt-leave_SCORM_2004.zip |
| HCMA-ORA-06-06 | Managing Exempt Time Off in Oracle | Leave Processing by Employee Type | 5 | HCM_Academy_06-06_exempt-time-off_SCORM_2004.zip |

#### Section 7: Costing, Records, & Reporting
Where pay is charged, the documents each transaction needs, and the reports that show your area's data.

| Code | Course title | Module | Minutes | File (in courses/07_Costing_Records_Reporting/) |
|---|---|---|---|---|
| HCMA-ORA-07-01 | Costing essentials: what it is, why it matters, and when to update it | Costing Fundamentals | 15 | HCM_Academy_07-01_costing-fundamentals_SCORM_2004.zip |
| HCMA-ORA-07-02 | Enter costing for a person | Costing Fundamentals | 12 | HCM_Academy_07-02_enter-edit-costing_SCORM_2004.zip |
| HCMA-ORA-07-03 | Add a document record | Document Records & Audit Requirements | 7 | HCM_Academy_07-03_add-document-record_SCORM_2004.zip |
| HCMA-ORA-07-04 | What to attach: documents by transaction | Document Records & Audit Requirements | 5 | HCM_Academy_07-04_what-to-attach_SCORM_2004.zip |
| HCMA-ORA-07-05 | Reporting basics: BI reporting, the Departmental Playbook, and running reports | Reporting Fundamentals | 9 | HCM_Academy_07-05_bi-intro-playbook_SCORM_2004.zip |
| HCMA-ORA-07-06 | Reporting 201 | Advanced Reporting | 6 | HCM_Academy_07-06_reporting-201_SCORM_2004.zip |
| HCMA-ORA-07-07 | Reporting 301 | Advanced Reporting | 8 | HCM_Academy_07-07_reporting-301_SCORM_2004.zip |

#### Section 8: Post-Assessment
The final check: 35 questions across all seven sections. 80% to pass, with one retake.

| Code | Course title | Minutes | Completes when | File (in assessments/) |
|---|---|---|---|---|
| HCMA-ORA-POST | HCM Academy Post-Assessment | 15 | Submitted. Passed at 80% (28 of 35), otherwise Failed. One retake. | HCM_Academy_08_Post-Assessment_SCORM_2004.zip |
<!-- COURSES:END -->

### Open items
| Item | Who to ask |
|---|---|
| The Specialization page, the My Learning page and the first-launch button in the enroll video were drawn from Oracle's documentation, not a Vanderbilt screenshot. Compare them with the live pages | Test in the test environment |
| Three course merges are undecided: VU Payroll Calendar into Payroll cadence, Background checks into Worker types, Add a document record with What to attach. Each would retire a code | Course owner |
| Exact menu names for Learning Content, Courses, Specializations and Access in Vanderbilt's Oracle Learning | HRIS |
| SCORM 2004 or 1.2: whether Oracle reads completion, pass or fail, and the score from the 2004 files | Test in the test environment (Step 6) |
| Whether a relaunch resumes the same attempt (needed for saved progress and the one-retake limit) | Test in the test environment |
| Whether the Vimeo videos play inside Oracle, and the Oracle content domain to allow in Vimeo | Test in the test environment, then Vimeo settings |
| The rule that defines the HCM audience | HRIS / Employee Records |
| Whether HCM Data Loader can bulk load the 61 content items and courses | HRIS |
| How a new content version, or a new course in a live section, affects learners in progress | Test in the test environment |
| Whether Section 8 can be locked until Sections 1 to 7 are complete | HRIS |
| Where Oracle shows the post-assessment's attempt comment and final-attempts objective, for the manager notification | Test in the test environment (job aid, Part 6) |
| Whether OTBI can report session time, per-answer interactions and attempts, or whether a BI Publisher report is needed | HRIS |

### Related
- **docs/Oracle_Specialization_Completion_Report_JobAid.md:** builds the OTBI report on these codes.
- **The completion dashboard (/completion/):** reads that report. Its course list, completion/catalog.js, has the same 59 codes.
- **docs/HCM_Academy_Oracle_Setup.xlsx:** every link, code and file, with columns to tick off.
- **docs/architecture/:** pictures of the academy, the Oracle setup, and how the pieces connect.
- **docs/Oracle_Specialization_Build.xlsx:** the older 38-course list. Do not use it for this setup.
