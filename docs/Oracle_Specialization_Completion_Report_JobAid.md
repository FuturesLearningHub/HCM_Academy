# Job Aid: Report Who Completed the Oracle HCM Specialization at 80%

**Owner:** HCM Academy (Learning Administrator) | **Last Updated:** Dec 16, 2026 | **Review Cadence:** After the first run in production, then after each Oracle quarterly update

**Use this to:** list every learner in the Oracle HCM Specialization with their result, and see who has completed HCM Academy by scoring 80% or higher on the post-assessment.

**You need:** OTBI access to the Learning subject areas (Learning Administrator, or a reporting role HRIS grants). OTBI applies your data security, so you see only the learners your role allows.

---

### What "complete at 80%" means
The Specialization has three parts. A learner has completed HCM Academy when all three are done:

| Part | Course code in Keywords | Done when |
|---|---|---|
| Section 0: Pre-Assessment | HCMA-ORA-PRE | Submitted. Not graded. |
| Sections 1 to 7: the 38 courses | HCMA-ORA-101 to HCMA-ORA-706 | Video watched and course page opened, for every course |
| Section 8: Post-Assessment | HCMA-ORA-POST | **Passed: 80% or higher (28 of 35)** |

**Read this before you trust a "Completed" status.** The post-assessment tells Oracle two things on every attempt: completed (the learner submitted it) and passed or failed (the score against 80%). So a learner who scored 70% can show the post-assessment as **Completed** with a result of **Failed**. Always report on the **passed result or the score**, never on the Completed status alone. The same applies to the Specialization's own status: check in the test environment (Part 4) whether Oracle marks the Specialization Completed after a failed post-assessment. Until you've confirmed it doesn't, use the post-assessment report in Part 2.

---

### Part 1: Quick look, no report needed
Use this for a fast count. Use Part 2 when you need a list to share or schedule.

1. Navigator > My Client Groups > Learning > Specializations.
2. Search **Oracle HCM Specialization** and open it.
3. Open the **Learners** (or **Enrollments**) tab. It lists each learner's status and progress.
4. Select a learner to see their status in each section, including Section 8, Post-Assessment.

---

### Part 2: Build the 80% completion report (one time)
1. Open **Reports and Analytics** (Navigator > Tools > Reports and Analytics), then select **Browse Catalog**.
2. Select **Create > Analysis**.
3. Choose the subject area **Learning - Learning Enrollment and Completion Real Time**.
4. Add these columns (drag them in from the left, in this order):

   | Folder | Column | Why |
   |---|---|---|
   | Learner | Person Number | Unique ID |
   | Learner | Learner Name (Display Name) | Who |
   | Learner | Work Email | To follow up |
   | Learner | Department, Business Unit (if listed) | To sort by area |
   | Learning Item | Learning Item Title | Which course |
   | Learning Item | Keywords | Holds the HCMA code |
   | Enrollment | Enrollment Status | Completed, In Progress, and so on |
   | Enrollment | Enrollment Date | When they started |
   | Enrollment | Completion Date | When they finished |
   | Enrollment | Score | The post-assessment percentage |
   | Enrollment | Success Status (Passed or Failed), if listed | The 80% result |
   | Assignment | Assignment Type, Due Date (if listed) | Required or Recommended |

5. Add the filters (Filters pane > Add filter on the column):
   - **Keywords contains HCMA-ORA-POST** (only the post-assessment).
   - **Score is greater than or equal to 80**, or **Success Status is equal to Passed** if your subject area has that column.
6. Sort by **Completion Date**, newest first.
7. Select **Results** to run it. Each row is one learner who completed HCM Academy at 80% or higher.
8. **Save As** in Shared Folders > Custom > HCM Academy, named **HCM Academy Completions (80 percent)**. Use My Folders if you don't have rights to Shared Folders.

**If a column isn't there:**

| Missing | What to do |
|---|---|
| Score and Success Status | Try the subject area **Learning - Learning Content Tracking Real Time** (or the closest name with "Content" or "Attempt"), which holds SCORM scores. If neither has the score, ask HRIS which subject area stores SCORM results. Don't fall back to Completed status alone. |
| Keywords | Filter on **Learning Item Title is equal to HCM Academy Post-Assessment** instead. |
| Department or Business Unit | Use the Learner's assignment folder, or leave it out. |

---

### Part 3: Two more views from the same report
Use **Save As** for each, so the 80% report stays as it is.

**A. Who is not there yet** (for follow-up)
- Change the Score filter to **Score is less than 80**, or **Success Status is equal to Failed**.
- These learners took the post-assessment and missed 80%. They can retake it. Their results page shows the sections below 80% to review first.

**B. Progress through the whole Specialization**
- Remove the Score filter. Change the Keywords filter to **Keywords contains HCMA-ORA** (every course).
- Turn on a pivot table: Learner Name in rows, Enrollment Status in columns, a count of Learning Item Title as the measure.
- A learner with 40 of 40 completed (the pre-assessment, 38 courses, and the post-assessment) and a passed post-assessment has finished.

---

### Part 4: Check it once in the test environment
Do this before you share the report in production.

1. Use two test learners: **Test Learner A** passes the post-assessment (28 or more correct) and **Test Learner B** fails it (27 or fewer).
2. Run the 80% report. Only Test Learner A should appear.
3. Run view A. Only Test Learner B should appear.
4. Open the Specialization's Learners tab (Part 1). Note Test Learner B's status for the Specialization:
   - **In Progress:** the Specialization status is safe to report on. Record that in the table below.
   - **Completed:** Oracle counts a failed attempt as complete. Report only from the 80% report in Part 2, and tell HRIS.
5. Have Test Learner B retake and pass. Confirm they move into the 80% report and out of view A.

| Check | Result | Date | By |
|---|---|---|---|
| 80% report shows only the passing learner | | | |
| Specialization status after a failed post-assessment | | | |
| A retake that passes moves the learner into the report | | | |

---

### Part 5: Export and schedule
- **Export:** with the results open, select **Export > Data > Excel** (or CSV for a large list).
- **Schedule:** in the catalog, select **More > Schedule** on the saved report. Set it to run monthly (or weekly during a launch), delivered to the Learning Administrator and the HCM Academy owner.
- **Handle exports securely.** They contain names and emails. Store and share them only as Vanderbilt policy allows.

---

### Notes
- These steps follow standard Oracle Learning and OTBI (Redwood). Menu names and column labels in Vanderbilt's Oracle may differ slightly. Where they do, use the closest match and update this job aid.
- The quizzes on the HCM Academy course pages are practice checks. Oracle doesn't receive those scores. The post-assessment is the only scored proof of completion.
- The post-assessment keeps the learner's best passing score once they pass, so a later retake never moves a learner from passed back to failed.

### Related documents
- Oracle_Specialization_Build.md (Step 8: Reporting)
- Oracle_Specialization_Update_Dec15.md
- HCM Academy courses: *Run the reports your area needs* (HCMA-ORA-704) and *Filter, schedule, and export your reports* (HCMA-ORA-705)
