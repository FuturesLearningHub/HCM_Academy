## Build Guide: Oracle HCM Specialization in Oracle Learning
**Owner:** HCM Academy (Learning Administrator) | **Last Updated:** Dec 15, 2026 | **Review Cadence:** Each time a course is added or a process document changes

> **Superseded Dec 18, 2026.** HCM Academy now loads into Oracle as SCORM files, one per course. Use docs/Oracle_Specialization_Setup_SCORM.md. This guide describes the older video-plus-web-link setup.

### Purpose
Deliver the 38 Oracle courses from HCM Academy as one Specialization in Oracle Learning, so HCMs can enroll, see their progress, and leaders can report on completion in Oracle.

### How it fits together
```
Specialization: Oracle HCM Specialization
  Section 0: Pre-Assessment (one course: the pre-assessment SCORM file; not graded)
  Section 1 to 7 (same names as the HCM Academy sections; completion rule: complete all)
    Course (one per HCM Academy course, 38 in all)
      Offering (self-paced, always open)
        Activity 1: the explainer video (uploaded to Oracle, tracked)
        Activity 2: the HCM Academy course page (web link: steps, job aid, quiz)
  Section 8: Post-Assessment (one course: the post-assessment SCORM file; 80% to pass)
```
The course pages stay on the HCM Academy site. Oracle holds the shell, the enrollment, and the completion record. When a process document changes, the course page is updated on the site and the link in Oracle never changes.

**Before you start**
- Do the whole build in a test environment first, then repeat it in production.
- These steps follow standard Oracle Learning (Redwood). Menu names and labels in Vanderbilt's Oracle may differ slightly. Where they do, use the closest match and note it in the Open items table at the end.
- You need the Learning Administrator role (or Learning Specialist with catalog rights). You also need the course list below, and the 38 video files and poster images from the repo.

---

### Step 1: Decide the settings (one time)
| Setting | Value |
|---|---|
| Specialization title | Oracle HCM Specialization |
| Short description | Every Oracle HCM transaction an HCM at Vanderbilt performs, with a narrated walkthrough, a job aid, and a check for each. |
| Audience | HCMs and HR partners who enter transactions in Oracle HCM (confirm the audience rule with HRIS) |
| Assignment | Recommended (self-enroll) at launch; Required for new HCMs, with a due date (for example, 90 days after the role starts) |
| Section order | Any order. Section 1 is recommended first. |
| Section completion rule | Complete all courses in the section |
| Total effort | 38 courses, about 4 hours 55 minutes |
| Course code | HCMA-ORA-SNN (S = section, NN = order). Oracle assigns its own course number, so put this code in each course's Keywords. That way admins can search by it. |
| Cover art | The video poster for each course: courses/&lt;slug&gt;/video/&lt;slug&gt;.jpg |

### Step 2: Load the content (38 times, or by bulk load)
For each course in the tables below, create two content items in the Learning content library:

1. **Video:**
   1. Navigator > My Client Groups > Learning > Learning Content (or Content Library) > Create > Video.
   2. Title: the course title, plus "(video)".
   3. Upload: the .mp4 from the Video file column.
   4. Completion: when the learner has watched the video. Use 90% if Oracle asks for a percentage.
2. **Web link:**
   1. Create > Web Link (it may be listed as URL or Online Content of type Web Link).
   2. Title: the course title, plus "(course page and job aid)".
   3. URL: from the Course page column.
   4. Completion: Learner marks complete. If that option is not offered, use "On launch".

If Video is not offered as a content type, skip it and use the web link only. The course page plays the video itself.

With more than a handful of courses, ask HRIS whether HCM Data Loader (LearningContentItem, LearningItem) is available for a bulk load. The tables below have every value it needs.

### Step 3: Create the 38 courses
For each course:

1. Navigator > My Client Groups > Learning > Courses > Create.
2. Fill in the course:
   - **Title:** the course title from the table.
   - **Short description:** the course's "What you'll learn" line from its HCM Academy page.
   - **Keywords:** the HCMA code, the module name, and "HCM Academy".
   - **Expected effort:** the Effort column.
   - **Cover image:** the course's poster (.jpg).
   - **Status:** Active.
3. **Offerings > Create:**
   - Type: Self-paced.
   - Title: the course title.
   - Start date: today, with no end date.
   - Language: English.
   - No capacity limit and no approval.
4. **Activities:**
   1. Add the video content item as Activity 1 (required).
   2. Add the web link as Activity 2 (required).
   3. Set completion to "All required activities".
5. Save and activate the offering. Save the course.

### Step 4: Create the Specialization shell
1. Navigator > My Client Groups > Learning > Specializations > Create.
2. Basic details:
   - Title, short description and cover art from Step 1.
   - Status: Active.
   - Start date: the launch date, with no end date.
3. **Sections:**
   1. Add seven sections with the names below. Use the description shown under each section heading.
   2. Set each section's rule to Complete all.
   3. Add Section 0, Pre-Assessment, first and Section 8, Post-Assessment, last (see "The two assessments" below).
   4. Leave the order of Sections 1 to 7 open (learners may go in any order). If Oracle allows it, make Section 8 available only after Sections 1 to 7 are complete; if not, the post-assessment still works on its own.
4. Add the courses to each section in the order in the tables. HCMA-ORA-308 (Set up Student Expense Only) was added on Dec 15, 2026: it goes second in Section 3, after Hire student workers, and keeps the code 308 so no other code changes. HCMA-ORA-309 (Hire a faculty member) was added on Dec 16, 2026: it goes before Early faculty hire in Section 3 and keeps the code 309, for the same reason.

**The two assessments** (one SCORM file each, built by `python3 tools/build_scorm.py` into `dist/assessments/`; use the SCORM 2004 files unless HRIS says Oracle needs 1.2):

| Section | Course title | Code | File | Completion |
|---|---|---|---|---|
| 0 Pre-Assessment | HCM Academy Pre-Assessment | HCMA-ORA-PRE | HCM_Academy_00_Pre-Assessment_SCORM_2004.zip | Completed when submitted. 21 questions, 3 per section. Not graded: results show the sections below 80%. |
| 8 Post-Assessment | HCM Academy Post-Assessment | HCMA-ORA-POST | HCM_Academy_08_Post-Assessment_SCORM_2004.zip | Passed at 80% (28 of 35). 35 questions, 5 per section. One retake: a second failure closes the assessment and flags the manager notification (see below). |

For each: Learning Content > Create > SCORM, upload the zip, then a course with one self-paced offering whose only activity is that content. The post-assessment's file carries the 80% mastery score, so Oracle records passed or failed. It also reports the learner's pre-assessment score, and shows the learner their growth from pre to post, overall and by section. Every answer is recorded as an interaction for item analysis.

**One retake, then the manager is notified.** A learner gets two attempts at the post-assessment. Each attempt is recorded on the learner's record as a learner comment (for example, "attempt 2 of 2: 74%, failed. Final closed: no retakes left. Notify the manager.") and in an objective named urn:vu:hcm-academy:assessment:final-attempts that holds the attempts used. A second failure marks that objective failed and closes the assessment, even after relaunch. Set the content so a relaunch resumes the same attempt (it keeps the learner's saved data); a setting that starts a new attempt on each launch would reset the count. To reopen a closed assessment after the learner has met with their manager, reset the learner's post-assessment attempt in Oracle, which gives them two more attempts. The manager notification itself is set up in Oracle: see the completion report job aid, Part 6.
5. Completion rule for the Specialization: Complete all sections.
6. Save. Keep it unpublished (hidden from the catalog) until Step 6 is done.

### Step 5: Access and assignment
1. On the Specialization, open Access (or Access Groups):
   - **Who:** the HCM audience from Step 1, as a rule (for example, by role or by a learner group HRIS maintains).
   - **What they can do:** self-enroll (Recommended).
2. **For new HCMs:** go to Navigator > My Client Groups > Learning > Learning Assignments > Create > Required.
   - Item: Oracle HCM Specialization.
   - Learners: the new-HCM rule.
   - Due date: the number of days from Step 1.
   - Turn on the default reminders.
3. Do not assign each course separately. Assigning the Specialization enrolls learners in its courses.

### Step 6: Test, then publish
**Test it with a test learner account:**
1. Enroll in the Specialization.
2. Open one course, watch the video, and open the web link.
3. Confirm that the course completes, the section counts it, and the progress bar moves.
4. Confirm the web link opens the right page for three courses, one from each of three different sections.

**Then publish:**
1. Publish (make visible in the catalog).
2. Repeat Steps 2 to 5 in production.
3. Confirm the report in Step 8 returns the test learner.

### Step 7: Keep it current
| When | What to do in Oracle |
|---|---|
| A process document updates a course | Nothing, if only the page changed. If the video was re-rendered, upload the new .mp4 as a new version of that course's video content item. |
| A coming-soon lesson becomes a course | Create its content and course (Steps 2 and 3), then add it to its section. Test in the test environment first how Oracle treats learners already in progress. If it reopens their completion, add new courses to a separate "New this quarter" section with the rule "Complete 0 of N" until the next yearly version. |
| A course is retired | Set the course to Inactive and remove it from its section. Completions already earned stay on the learner's record. |

### Step 8: Reporting
- OTBI subject area **Learning - Learning Enrollment and Completion Real Time**: filter on Learning Item Title = Oracle HCM Specialization for overall status.
- Filter on Keywords containing "HCMA-ORA" for course-level status.
- The pre-assessment and post-assessment are the scored proof: filter on HCMA-ORA-PRE and HCMA-ORA-POST for each learner's score, and compare them for growth. The post-assessment's record also carries the pre score.
- The quizzes on the course pages are practice checks; Oracle does not see those scores.

---

### Course list
Sections and their descriptions for Step 4:
1. **HCM Foundations:** Finding people and reading the record in Oracle.
2. **Hiring & Position Management:** Positions, requisitions, and hires in Oracle.
3. **Special Employee Populations:** Students, faculty, non-workers, and multiple assignments.
4. **Payroll & Compensation:** One-time and recurring payments in Individual Compensation.
5. **Employee Changes:** Assignments, salary, promotions, transfers, and separations.
6. **Leave Administration:** Leave requests and absences in Oracle Absence Management.
7. **Costing, Records, & Reporting:** Costing, document records, and Oracle BI reports.

#### Section 1: HCM Foundations

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-101 | Find a person, read the record, and track your approvals | Oracle Foundations & Data Integrity | 9 min | https://hcmacademy-two.vercel.app/courses/quick-actions-person-info/ | courses/quick-actions-person-info/video/quick-actions-person-info.mp4 |

#### Section 2: Hiring & Position Management

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-201 | Job architecture, part 2 | Job Architecture & Position Foundations | 4 min | https://hcmacademy-two.vercel.app/courses/job-architecture-oracle/ | courses/job-architecture-oracle/video/job-architecture-oracle.mp4 |
| HCMA-ORA-202 | Create a position | Position Management | 11 min | https://hcmacademy-two.vercel.app/courses/create-position/ | courses/create-position/video/create-position.mp4 |
| HCMA-ORA-203 | Update a position | Position Management | 6 min | https://hcmacademy-two.vercel.app/courses/update-position/ | courses/update-position/video/update-position.mp4 |
| HCMA-ORA-204 | Create a requisition | Recruiting & Hiring Setup | 11 min | https://hcmacademy-two.vercel.app/courses/create-requisition/ | courses/create-requisition/video/create-requisition.mp4 |
| HCMA-ORA-205 | Convert a pending worker | Hire & Rehire Employees | 10 min | https://hcmacademy-two.vercel.app/courses/convert-pending-worker/ | courses/convert-pending-worker/video/convert-pending-worker.mp4 |
| HCMA-ORA-206 | Rehires and eligibility | Hire & Rehire Employees | 5 min | https://hcmacademy-two.vercel.app/courses/rehire-eligibility/ | courses/rehire-eligibility/video/rehire-eligibility.mp4 |

#### Section 3: Special Employee Populations

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-301 | Hire student workers | Student Employment | 6 min | https://hcmacademy-two.vercel.app/courses/student-workers/ | courses/student-workers/video/student-workers.mp4 |
| HCMA-ORA-308 | Set up Student Expense Only | Student Employment | 8 min | https://hcmacademy-two.vercel.app/courses/student-expense-only/ | courses/student-expense-only/video/student-expense-only.mp4 |
| HCMA-ORA-309 | Hire a faculty member | Faculty & Academic Appointments | 14 min | https://hcmacademy-two.vercel.app/courses/hire-faculty/ | courses/hire-faculty/video/hire-faculty.mp4 |
| HCMA-ORA-302 | Early faculty hire | Faculty & Academic Appointments | 9 min | https://hcmacademy-two.vercel.app/courses/early-faculty-hire/ | courses/early-faculty-hire/video/early-faculty-hire.mp4 |
| HCMA-ORA-303 | Faculty early retirement (FERDC) | Faculty & Academic Appointments | 8 min | https://hcmacademy-two.vercel.app/courses/ferdc/ | courses/ferdc/video/ferdc.mp4 |
| HCMA-ORA-304 | FERDC to Emeritus | Faculty & Academic Appointments | 6 min | https://hcmacademy-two.vercel.app/courses/emeritus/ | courses/emeritus/video/emeritus.mp4 |
| HCMA-ORA-305 | Change student and faculty assignments | Faculty & Academic Appointments | 6 min | https://hcmacademy-two.vercel.app/courses/student-faculty-changes/ | courses/student-faculty-changes/video/student-faculty-changes.mp4 |
| HCMA-ORA-306 | Add a non-worker | Non-Workers, Interns, & Special Worker Types | 8 min | https://hcmacademy-two.vercel.app/courses/hire-non-worker/ | courses/hire-non-worker/video/hire-non-worker.mp4 |
| HCMA-ORA-307 | Add an assignment, or a work relationship | Multiple Assignments & Work Relationships | 10 min | https://hcmacademy-two.vercel.app/courses/add-assignment/ | courses/add-assignment/video/add-assignment.mp4 |

#### Section 4: Payroll & Compensation

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-401 | Add a one-time payment | Individual Compensation | 6 min | https://hcmacademy-two.vercel.app/courses/sign-on-bonus/ | courses/sign-on-bonus/video/sign-on-bonus.mp4 |
| HCMA-ORA-402 | Add a staff supplement | Individual Compensation | 8 min | https://hcmacademy-two.vercel.app/courses/staff-supplement/ | courses/staff-supplement/video/staff-supplement.mp4 |
| HCMA-ORA-403 | Process grossed-up additional compensation | Individual Compensation | 6 min | https://hcmacademy-two.vercel.app/courses/net-one-time-stipend/ | courses/net-one-time-stipend/video/net-one-time-stipend.mp4 |
| HCMA-ORA-404 | Request an off-cycle payment or a watch list item | Individual Compensation | 9 min | https://hcmacademy-two.vercel.app/courses/off-cycle-payment/ | courses/off-cycle-payment/video/off-cycle-payment.mp4 |

#### Section 5: Employee Changes

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-501 | Change an assignment | Assignment Management | 8 min | https://hcmacademy-two.vercel.app/courses/change-assignment/ | courses/change-assignment/video/change-assignment.mp4 |
| HCMA-ORA-502 | Change working hours | Assignment Management | 6 min | https://hcmacademy-two.vercel.app/courses/change-working-hours/ | courses/change-working-hours/video/change-working-hours.mp4 |
| HCMA-ORA-503 | Move direct reports | Assignment Management | 7 min | https://hcmacademy-two.vercel.app/courses/direct-reports/ | courses/direct-reports/video/direct-reports.mp4 |
| HCMA-ORA-504 | Change salary | Promotions, Transfers, & Salary Changes | 8 min | https://hcmacademy-two.vercel.app/courses/change-salary/ | courses/change-salary/video/change-salary.mp4 |
| HCMA-ORA-505 | Promote an employee | Promotions, Transfers, & Salary Changes | 6 min | https://hcmacademy-two.vercel.app/courses/promote/ | courses/promote/video/promote.mp4 |
| HCMA-ORA-506 | Transfer or promote, with or without a requisition | Promotions, Transfers, & Salary Changes | 7 min | https://hcmacademy-two.vercel.app/courses/transfer-without-requisition/ | courses/transfer-without-requisition/video/transfer-without-requisition.mp4 |
| HCMA-ORA-507 | Voluntary termination | Separations & Offboarding | 8 min | https://hcmacademy-two.vercel.app/courses/voluntary-termination/ | courses/voluntary-termination/video/voluntary-termination.mp4 |
| HCMA-ORA-508 | Involuntary termination (misconduct) | Separations & Offboarding | 7 min | https://hcmacademy-two.vercel.app/courses/involuntary-termination/ | courses/involuntary-termination/video/involuntary-termination.mp4 |
| HCMA-ORA-509 | Reduction in force | Separations & Offboarding | 7 min | https://hcmacademy-two.vercel.app/courses/reduction-in-force/ | courses/reduction-in-force/video/reduction-in-force.mp4 |
| HCMA-ORA-510 | End one job, or end employment | Separations & Offboarding | 8 min | https://hcmacademy-two.vercel.app/courses/end-assignment-vs-terminate/ | courses/end-assignment-vs-terminate/video/end-assignment-vs-terminate.mp4 |

#### Section 6: Leave Administration

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-601 | Follow a leave request through approval | Leave Administration Fundamentals | 6 min | https://hcmacademy-two.vercel.app/courses/leave-workflows/ | courses/leave-workflows/video/leave-workflows.mp4 |
| HCMA-ORA-602 | Enter FMLA and TMLA leave correctly | Leave Administration Fundamentals | 7 min | https://hcmacademy-two.vercel.app/courses/fmla-tmla-transactions/ | courses/fmla-tmla-transactions/video/fmla-tmla-transactions.mp4 |
| HCMA-ORA-603 | Manage exempt time off | Leave Processing by Employee Type | 5 min | https://hcmacademy-two.vercel.app/courses/exempt-time-off/ | courses/exempt-time-off/video/exempt-time-off.mp4 |

#### Section 7: Costing, Records, & Reporting

| Code | Course title | Module | Effort | Course page (web link) | Video file in the repo |
|---|---|---|---|---|---|
| HCMA-ORA-701 | Costing: what it is, why it matters, and when to update it | Costing Fundamentals | 15 min | https://hcmacademy-two.vercel.app/courses/costing-fundamentals/ | courses/costing-fundamentals/video/costing-fundamentals.mp4 |
| HCMA-ORA-702 | Enter costing for a person | Costing Fundamentals | 12 min | https://hcmacademy-two.vercel.app/courses/enter-edit-costing/ | courses/enter-edit-costing/video/enter-edit-costing.mp4 |
| HCMA-ORA-703 | Add a document record | Document Records & Audit Requirements | 7 min | https://hcmacademy-two.vercel.app/courses/add-document-record/ | courses/add-document-record/video/add-document-record.mp4 |
| HCMA-ORA-704 | Run the reports your area needs | Reporting Fundamentals | 9 min | https://hcmacademy-two.vercel.app/courses/bi-intro-playbook/ | courses/bi-intro-playbook/video/bi-intro-playbook.mp4 |
| HCMA-ORA-705 | Filter, schedule, and export your reports | Advanced Reporting | 6 min | https://hcmacademy-two.vercel.app/courses/reporting-201/ | courses/reporting-201/video/reporting-201.mp4 |
| HCMA-ORA-706 | Build your own analysis | Advanced Reporting | 8 min | https://hcmacademy-two.vercel.app/courses/reporting-301/ | courses/reporting-301/video/reporting-301.mp4 |

### Open items
| Item | Who to ask |
|---|---|
| Exact menu names for Courses, Specializations, Learning Content, and Access in Vanderbilt's Oracle Learning | HRIS |
| Whether Video is an available content type, and its completion options | HRIS |
| The rule that defines the HCM audience | HRIS / Employee Records |
| Whether HCM Data Loader can bulk load the 38 courses | HRIS |
| How adding a course to a live section affects learners in progress | Test in the test environment |
| SCORM 1.2 or 2004 for the two assessment files, and whether a relaunch keeps the saved attempt count (it must, for the one-retake limit) | HRIS (test both files in the test environment) |
| Where Oracle shows the post-assessment's learner comments and the final-attempts objective, so the manager notification can use them | HRIS (test in the test environment) |
| Whether Section 8 can be locked until Sections 1 to 7 are complete | HRIS |

The workbook docs/Oracle_Specialization_Build.xlsx has every value in this guide, with links, ready for entry or a bulk load.
