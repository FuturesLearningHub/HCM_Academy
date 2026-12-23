# Job Aid: HCM Academy Results in Oracle (Complete, Pass or Fail, Final %)

**Owner:** HCM Academy (Learning Administrator) | **Last Updated:** Dec 18, 2026 | **Review Cadence:** After the first run in production, then after each Oracle quarterly update

One OTBI report shows every learner in the HCM Academy Specialization with Complete or Not complete for each course, Pass or Fail on the post-assessment, and their final score in %. A learner has completed HCM Academy when every course is Complete and the post-assessment is Pass (80% or higher, 28 of 35). Learners get one retake; a second failure notifies their manager (Part 6).

## Before you start

**You need:** OTBI access to the Learning subject areas (Learning Administrator, or a reporting role HRIS grants). OTBI applies your data security, so you see only the learners your role allows.

**What "complete at 80%" means.** All three parts of the Specialization are done:

| Part | Course code in Keywords | Done when |
|---|---|---|
| Section 0: Pre-Assessment | HCMA-ORA-PRE | Submitted. Not graded. |
| Sections 1 to 7: the 59 courses | HCMA-ORA-01-01 to HCMA-ORA-07-07 | Every course's knowledge check answered right (the course's SCORM file then reports Completed) |
| Section 8: Post-Assessment | HCMA-ORA-POST | **Passed: 80% or higher (28 of 35)**, within two attempts |

**Report on the score, not on Completed.** The post-assessment tells Oracle two things on every attempt: completed (submitted) and passed or failed (the score against 80%). A learner who scored 70% can show **Completed** with a result of **Failed**. Always filter on the score or the Passed result. Until Part 4 confirms otherwise, don't rely on the Specialization's own Completed status either.

## Part 1: Quick look, no report needed

1. Navigator > My Client Groups > Learning > Specializations.
2. Search **HCM Academy** and open it.
3. Open the **Learners** (or **Enrollments**) tab. It lists each learner's status and progress.
4. Select a learner to see their status in each section, including Section 8, Post-Assessment.

## Part 2: Build the HCM Academy results report (one time)

One report shows, for every learner: **Complete** or **Not complete** for each course, **Pass** or **Fail** on the post-assessment (the final), and the **final score in %**.

**What it looks like (summary view):**

| Learner | HCMA-ORA-PRE | HCMA-ORA-01-01 | HCMA-ORA-01-02 | ... | HCMA-ORA-07-07 | HCMA-ORA-POST | Final % |
|---|---|---|---|---|---|---|---|
| Jordan Ellis | Complete | Complete | Complete | ... | Complete | Pass | 86 |
| Riley Chen | Complete | Complete | Not complete | ... | Not complete | Fail | 71 |
| Sam Ortiz | Complete | Not complete | Not complete | ... | Not complete | Not taken | |

### Step A: Start the analysis
1. Open **Reports and Analytics** (Navigator > Tools > Reports and Analytics), then select **Browse Catalog**.
2. Select **Create > Analysis**.
3. Choose the subject area **Learning - Learning Enrollment and Completion Real Time**.

### Step B: Add the columns
| Folder | Column | Why |
|---|---|---|
| Learner | Person Number | Unique ID |
| Learner | Learner Name (Display Name) | Who |
| Learner | Department, Business Unit (if listed) | To sort by area |
| Learning Item | Keywords | Holds the course code (HCMA-ORA-PRE, -01-01 to -07-07, -POST) |
| Learning Item | Learning Item Title | The course name |
| Enrollment | Enrollment Status | Feeds the Result column |
| Enrollment | Completion Date | When they finished |
| Enrollment | Score | Feeds Result and Final % (see **If the score isn't in the report**) |

### Step C: Add two calculated columns
For each: on any column, select **Edit Formula**, check **Custom Headings**, name it, and paste the formula. Use the formula editor's column list to insert each column, so the names match your Oracle exactly.

**Result** (Complete, Not complete, Pass, Fail or Not taken):
```
CASE
  WHEN "Learning Item"."Keywords" LIKE '%HCMA-ORA-POST%' THEN
    CASE
      WHEN "Enrollment"."Score" IS NULL THEN 'Not taken'
      WHEN "Enrollment"."Score" >= 80 THEN 'Pass'
      ELSE 'Fail'
    END
  WHEN "Enrollment"."Enrollment Status" = 'Completed' THEN 'Complete'
  ELSE 'Not complete'
END
```

**Final %** (the post-assessment score; blank on every other course):
```
CASE WHEN "Learning Item"."Keywords" LIKE '%HCMA-ORA-POST%'
     THEN "Enrollment"."Score" END
```

If your score column is scaled from 0 to 1, use **>= 0.8** in Result and multiply by 100 in Final %.

### Step D: Filter
- **Keywords contains HCMA-ORA** (the pre-assessment, the 59 courses and the post-assessment, and nothing else in Oracle Learning).
- Optional: Department or Business Unit, to report on one area.

### Step E: Build the two views
**Detail view (one row per learner per course).** On the Results tab, edit the table: Learner Name, Person Number, Keywords, Learning Item Title, Result, Final %, Completion Date. Sort by Learner Name, then Keywords. The two digits after HCMA-ORA- are the section (HCMA-ORA-03-xx = Section 3).

**Summary view (one row per learner, as shown above).**
1. Select **New View > Pivot Table**.
2. **Rows:** Learner Name, Person Number.
3. **Columns:** Keywords.
4. **Measures:** Result. If Oracle won't take Result as a measure, open its Column Properties > Edit Formula > Aggregation Rule and set it to **Max**.
5. Add **Final %** as a second measure (aggregation **Max**). Its value appears under HCMA-ORA-POST; hide the other Final % cells or ignore them.
6. Keep both views on the compound layout.

### Step F: Save
**Save As** in Shared Folders > Custom > HCM Academy, named **HCM Academy Results**. Use My Folders if you don't have rights to Shared Folders.

**Note:** a course appears for a learner once they're enrolled in it. Enrolling in the Specialization enrolls them in all its courses, so every course shows as a row. A course with no row for a learner means they aren't enrolled in the Specialization.

**If a column isn't there:**

| Missing | What to do |
|---|---|
| Score and Success Status | The score is required. Follow **If the score isn't in the report** below before you use the report. |
| Keywords | Filter on **Learning Item Title is equal to HCM Academy Post-Assessment** instead. |
| Department or Business Unit | Use the Learner's assignment folder, or leave it out. |

### If the score isn't in the report
The post-assessment sends Oracle the score on every attempt, as a raw score from 0 to 100 and a scaled score from 0 to 1, plus Passed or Failed. Find where your Oracle keeps it, in this order:
1. **Same subject area, other folders.** Look under folders named Content, Attempt, Activity or Learning Record for **Score**, **Raw Score** or **Scaled Score**.
2. **Content tracking subject area.** Build the same report in **Learning - Learning Content Tracking Real Time** (or the closest name with "Content" or "Attempt"). Add Person Number, Learner Name, Learning Item Title, Attempt Date and the score.
3. **Ask HRIS for a BI Publisher report** on the SCORM tracking data for **HCM Academy Post-Assessment**. It needs Person Number, Learner Name, Attempt Date, Raw Score and Success Status.
4. **One learner at a time, meanwhile.** Open the learner's learning record for HCM Academy Post-Assessment and view the attempt details, which usually show the score.

**Reading the score:** a raw score of 80 or higher passes. A scaled score of 0.80 or higher passes. Once a learner passes, the score shown is their best passing score; before that, it's their latest attempt.

## Part 3: Two filtered copies
Use **Save As** for each, so HCM Academy Results stays as it is. Add the filter to the copy.
- **Completed HCM Academy:** Keywords contains HCMA-ORA-POST, and Result is equal to Pass. One row per learner who finished, with their final %.
- **Needs follow-up:** Keywords contains HCMA-ORA-POST, and Result is equal to Fail. After one failure, the learner has one retake left; after two, the assessment is closed and Part 6 applies.

## Part 4: Check it once in the test environment
Do this before you share the report in production.
1. Use three test learners: **Test Learner A** passes the post-assessment (28 or more correct). **Test Learner B** fails, then passes on the retake. **Test Learner C** fails twice (27 or fewer each time).
2. Run HCM Academy Results. Check each learner's courses show Complete or Not complete correctly, that A and B show Pass with their %, and that C shows Fail with theirs.
3. Relaunch the post-assessment as Test Learner C. It should open on "You've used your retake," with no questions.
4. Open the Specialization's Learners tab (Part 1) and note Test Learner C's Specialization status:
    - **In Progress:** the Specialization status is safe to report on.
    - **Completed:** Oracle counts a failed attempt as complete. Report only from HCM Academy Results, and tell HRIS.
5. Find Test Learner C's attempt record for Part 6 (the learner comment "attempt 2 of 2 ... Notify the manager," or the final-attempts objective). Note where Oracle shows it.
6. Reset Test Learner C's post-assessment attempt. Confirm the assessment opens again.

| Check | Result | Date | By |
|---|---|---|---|
| Final % shows each test learner's score (for example, 86 and 71) | | | |
| Courses show Complete and Not complete correctly | | | |
| Post-assessment shows Pass for A and B and Fail for C | | | |
| C's relaunch shows the closed page, with no questions | | | |
| Where C's second-failure record appears (for Part 6) | | | |
| Specialization status after a failed post-assessment | | | |
| A reset reopens the assessment for C | | | |

## Part 5: Export and schedule
- **Export:** with the results open, select **Export > Data > Excel** (or CSV for a large list).
- **Schedule:** in the catalog, select **More > Schedule** on the saved report. Run it monthly (or weekly during a launch), delivered to the Learning Administrator and the HCM Academy owner. For a daily email at 9 AM that Power Automate saves to the HCM SharePoint site, use docs/HCM_Academy_Engagement_Report_Delivery.md.
- **Handle exports securely.** They contain names and emails. Store and share them only as Vanderbilt policy allows.

## Part 6: Manager notification on a second failure
**The rule:** a learner gets the post-assessment and one retake. If they miss 80% on both, the assessment closes and their manager is notified. The learner sees: "Your manager will be notified, and the HCM Academy team will contact you about next steps."

**What the post-assessment records** (so Oracle can trigger the notification):
- A learner comment on every attempt, for example "HCM Academy post-assessment, attempt 2 of 2: 74%, failed. Final closed: no retakes left. Notify the manager."
- An objective named **urn:vu:hcm-academy:assessment:final-attempts**: its score is the attempts used (1 or 2), and it is **failed** only when the assessment is closed.

**Set up the notification (pick one, with HRIS):**
1. **OTBI agent (preferred).** Save a copy of HCM Academy Results named **HCM Academy Final Closed**, filtered to the post-assessment and to learners whose attempt record shows the final closed (the final-attempts objective failed, or the learner comment containing "Final closed"). Add the learner's manager and the manager's email or user name. Then select **More > Schedule** to create an agent that runs daily. On **Condition**, deliver only when the report returns rows. On **Recipients**, choose to determine recipients from the content, using the manager column. Add the HCM Academy owner as a copy.
2. **HCM alert.** If HRIS uses Alerts Composer, ask for an alert on the same condition, sent to the learner's line manager.
3. **Manual, until 1 or 2 is live.** Each week, run the **Needs follow-up** copy (Part 3). For each learner with Fail, open their post-assessment attempt details. If it shows attempt 2 of 2, email their manager using the template below.

**Manager email template:**
> Subject: HCM Academy post-assessment: next steps for [Learner Name]
>
> [Learner Name] took the HCM Academy post-assessment twice and scored below the 80% needed to complete it ([first score]% and [second score]%). Please meet with them to review the sections they scored lowest in. After you've met, reply to this email and we'll reopen the assessment for them.

**To reopen:** after the manager confirms they've met with the learner, reset the learner's post-assessment attempt in Oracle. That gives the learner two new attempts.

## Notes
- These steps follow standard Oracle Learning and OTBI (Redwood). Menu names and column labels in Vanderbilt's Oracle may differ slightly. Where they do, use the closest match and update this job aid.
- The quizzes on the HCM Academy course pages are practice checks. Oracle doesn't receive those scores. The post-assessment is the only scored proof of completion.
- Once a learner passes, the post-assessment keeps their best passing score, so a later retake never moves them from passed back to failed.
- The attempt count lives in the learner's saved data for the post-assessment. Oracle must resume the same attempt on relaunch for the limit to hold (Oracle Specialization build guide, Open items).
- Related: Oracle_Specialization_Setup_SCORM.md (Step 8: Reporting) and the HCM Academy courses *Reporting basics: BI reporting, the Departmental Playbook, and running reports* (HCMA-ORA-07-05) and *Reporting 201* (HCMA-ORA-07-06).
