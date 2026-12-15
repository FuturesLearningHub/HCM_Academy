## Update Guide: Oracle HCM Specialization, Dec 15, 2026 changes
**Owner:** HCM Academy (Learning Administrator) | **Last Updated:** Dec 15, 2026 | **Applies to:** the Specialization already built in Oracle Learning

### Purpose
Bring the Oracle HCM Specialization in line with HCM Academy after the Dec 15, 2026 audit of the videos, job aids, and steps. Use this guide on the Specialization that is already built. For a new build, use docs/Oracle_Specialization_Build.md, which already includes these changes.

### What changes
| # | Change | Where |
|---|---|---|
| 1 | Add one new course: Set up Student Expense Only | Section 3 |
| 2 | Rename one course: Request an off-cycle payment or a watch list item | Section 4 |
| 3 | Update the expected effort on four courses | Sections 3, 4, 5 |
| 4 | Upload a new video version for 30 courses | Sections 2 to 7 |
| 5 | Update the Specialization description: 38 courses | Specialization |
| 6 | Upload a new post-assessment version, when the new file is ready | Section 8 |

Course codes do not change. The new course takes the next free code in its section, HCMA-ORA-308.

**Before you start**
- Make the changes in the test environment first, then repeat them in production.
- Get the files: the ZIP HCM_Academy_Audit_Video_Replacements.zip has the new videos in section folders. The same files are in the repo under courses/&lt;slug&gt;/video/.
- Check first, in the test environment, how Oracle treats learners already in progress when a course is added to a live section (see Step 1, item 5).

---

### Step 1: Add the new course
1. **Load the content** (Learning Content > Create):
   - **Video:** title "Set up Student Expense Only (video)"; upload 3 Special Employee Populations/student-expense-only.mp4 from the ZIP; completion when watched (90% if Oracle asks for a percentage).
   - **Web link:** title "Set up Student Expense Only (course page and job aid)"; URL https://hcmacademy-two.vercel.app/courses/student-expense-only/; completion "Learner marks complete" (or "On launch").
2. **Create the course** (Courses > Create):
   - Title: Set up Student Expense Only
   - Short description: Set up a student so they can be reimbursed for expenses, with a work relationship on the Student Expense Only position.
   - Keywords: HCMA-ORA-308, Student Employment, HCM Academy
   - Expected effort: 8 minutes
   - Cover image: courses/student-expense-only/video/student-expense-only.jpg
   - Status: Active
3. **Offering:** self-paced, English, today with no end date, no capacity, no approval. Activity 1: the video. Activity 2: the web link. Completion: all required activities. Activate the offering.
4. **Add it to the Specialization:** Section 3, Special Employee Populations, second in the list, right after Hire student workers. The section count goes from 7 to 8.
5. **Learners already in progress:** after you add the course, check a test learner who had finished Section 3.
   - If Section 3 still shows complete, you are done.
   - If Section 3 reopened, decide with HRIS: keep it (Student Expense Only becomes required for everyone), or move the course to a section named "New this quarter" with the rule "Complete 0 of 1" until the next yearly version.

### Step 2: Rename one course
1. Courses > search "Request an off-cycle payment" > open it.
2. Title: **Request an off-cycle payment or a watch list item**.
3. Rename its two content items to match: "(video)" and "(course page and job aid)".
4. Save. Completions already earned stay on the learner's record.

### Step 3: Update expected effort
| Code | Course | Was | Now |
|---|---|---|---|
| HCMA-ORA-306 | Add a non-worker | 3 min | 8 min |
| HCMA-ORA-402 | Add a staff supplement | 7 min | 8 min |
| HCMA-ORA-404 | Request an off-cycle payment or a watch list item | 6 min | 9 min |
| HCMA-ORA-508 | Involuntary termination (misconduct) | 6 min | 7 min |

Courses > open the course > Expected effort > Save.

### Step 4: Upload the new videos
For each course below:
1. Learning Content > search the course title plus "(video)" > open it.
2. Upload a new version (it may be labeled Replace, New Version, or Edit > Upload). Upload the file from the ZIP.
3. Keep the same completion rule: when watched (90%).
4. Save and publish the new version. The course, its offering and the learners' completions stay as they are.

If Oracle does not allow a new version of a video item, create a new video content item with the same title, swap it in as Activity 1 on the offering, and set the old item to Inactive. Test this with one course first.

| # | Code | Course | File in the ZIP |
|---|---|---|---|
| 1 | HCMA-ORA-202 | Create a position | 2 Hiring and Position Management/create-position.mp4 |
| 2 | HCMA-ORA-203 | Update a position | 2 Hiring and Position Management/update-position.mp4 |
| 3 | HCMA-ORA-204 | Create a requisition | 2 Hiring and Position Management/create-requisition.mp4 |
| 4 | HCMA-ORA-205 | Convert a pending worker | 2 Hiring and Position Management/convert-pending-worker.mp4 |
| 5 | HCMA-ORA-206 | Rehires and eligibility | 2 Hiring and Position Management/rehire-eligibility.mp4 |
| 6 | HCMA-ORA-301 | Hire student workers | 3 Special Employee Populations/student-workers.mp4 |
| 7 | HCMA-ORA-308 | Set up Student Expense Only | 3 Special Employee Populations/student-expense-only.mp4 |
| 8 | HCMA-ORA-302 | Early faculty hire | 3 Special Employee Populations/early-faculty-hire.mp4 |
| 9 | HCMA-ORA-305 | Change student and faculty assignments | 3 Special Employee Populations/student-faculty-changes.mp4 |
| 10 | HCMA-ORA-306 | Add a non-worker | 3 Special Employee Populations/hire-non-worker.mp4 |
| 11 | HCMA-ORA-401 | Add a one-time payment | 4 Payroll and Compensation/sign-on-bonus.mp4 |
| 12 | HCMA-ORA-402 | Add a staff supplement | 4 Payroll and Compensation/staff-supplement.mp4 |
| 13 | HCMA-ORA-403 | Process grossed-up additional compensation | 4 Payroll and Compensation/net-one-time-stipend.mp4 |
| 14 | HCMA-ORA-404 | Request an off-cycle payment or a watch list item | 4 Payroll and Compensation/off-cycle-payment.mp4 |
| 15 | HCMA-ORA-501 | Change an assignment | 5 Employee Changes/change-assignment.mp4 |
| 16 | HCMA-ORA-502 | Change working hours | 5 Employee Changes/change-working-hours.mp4 |
| 17 | HCMA-ORA-504 | Change salary | 5 Employee Changes/change-salary.mp4 |
| 18 | HCMA-ORA-505 | Promote an employee | 5 Employee Changes/promote.mp4 |
| 19 | HCMA-ORA-506 | Transfer or promote, with or without a requisition | 5 Employee Changes/transfer-without-requisition.mp4 |
| 20 | HCMA-ORA-507 | Voluntary termination | 5 Employee Changes/voluntary-termination.mp4 |
| 21 | HCMA-ORA-508 | Involuntary termination (misconduct) | 5 Employee Changes/involuntary-termination.mp4 |
| 22 | HCMA-ORA-509 | Reduction in force | 5 Employee Changes/reduction-in-force.mp4 |
| 23 | HCMA-ORA-510 | End one job, or end employment | 5 Employee Changes/end-assignment-vs-terminate.mp4 |
| 24 | HCMA-ORA-602 | Enter FMLA and TMLA leave correctly | 6 Leave Administration/fmla-tmla-transactions.mp4 |
| 25 | HCMA-ORA-603 | Manage exempt time off | 6 Leave Administration/exempt-time-off.mp4 |
| 26 | HCMA-ORA-701 | Costing: what it is, why it matters, and when to update it | 7 Costing Records and Reporting/costing-fundamentals.mp4 |
| 27 | HCMA-ORA-702 | Enter costing for a person | 7 Costing Records and Reporting/enter-edit-costing.mp4 |
| 28 | HCMA-ORA-703 | Add a document record | 7 Costing Records and Reporting/add-document-record.mp4 |
| 29 | HCMA-ORA-704 | Run the reports your area needs | 7 Costing Records and Reporting/bi-intro-playbook.mp4 |
| 30 | HCMA-ORA-705 | Filter, schedule, and export your reports | 7 Costing Records and Reporting/reporting-201.mp4 |

The ZIP also has 14 videos for HCM Academy courses that are not in the Specialization (overviews and process courses, plus part-two videos). Those only need Replace on Vimeo, not Oracle.

### Step 5: Update the Specialization description
1. Specializations > Oracle HCM Specialization > Edit.
2. In the description, change "37 courses" to **38 courses**. "About 5 hours" stays: the courses now total 4 hours 55 minutes.
3. Optional:
   - Section 4 description: "One-time and recurring payments, and off-cycle requests." The off-cycle course is a form request, not Individual Compensation.
   - Learning Item Owner: replace "Learning Department" with the owning team's name.
4. Save.

### Step 6: Post-assessment (when the new file is ready)
One question in the post-assessment changed: question 33 now names the **HCM Cost Allocation Verification Plan report**. The pre-assessment did not change.
1. When HCM Academy sends the new file HCM_Academy_08_Post-Assessment_SCORM_2004.zip, open Learning Content > HCM Academy Post-Assessment.
2. Upload it as a new version and publish.
3. Test with a test learner: take it, confirm the score and pass or fail are recorded.

Until then, the current post-assessment still works. Only the report name in one question is out of date.

### Step 7: Test, then repeat in production
1. With a test learner:
   - Open three updated courses and confirm the new video plays (for example, Create a position now has 16 steps and ends with Created by Me).
   - Open Set up Student Expense Only: the video plays, the web link opens the right page, and the course completes.
   - Confirm Section 3 counts 8 courses.
2. Repeat Steps 1 to 6 in production.
3. Run the OTBI report (Learning Enrollment and Completion Real Time, Keywords contains HCMA-ORA) and confirm HCMA-ORA-308 shows up.

### Open items
| Item | Who to ask |
|---|---|
| How adding a course to a live section affects learners who already finished it | Test in the test environment, then HRIS |
| Whether a video content item can take a new version, or has to be swapped | HRIS (test with one course) |
| Whether to rename "Involuntary termination (misconduct)" to "Involuntary termination": the course now covers performance, misconduct and job abandonment | HCM Academy owner. If renamed, the site changes first, then rename it in Oracle the same way as Step 2. |
