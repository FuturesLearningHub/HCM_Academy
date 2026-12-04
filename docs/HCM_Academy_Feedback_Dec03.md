# HCM Academy Feedback (Dec 3, 2026): what changed and what is still open

Source: "HCM Academy Feedback" PDF, the HRIS and Talent Acquisition review of every section (25 pages).
Course edits live in `tools/feedback_dec03.py`, which runs last in `tools/course_content.py`. Each changed course
has a Dec 3, 2026 entry on the What changed page.

## Applied in this update

**Whole site**
- Cutoffs: course text no longer names fixed dates such as the 18th or December. Every cutoff now points to the HR/Payroll Calendar. The text covers semi-monthly exempt pay and Central time, and says payroll "locks" time cards.
- Who else acts: most transactions now read "Your business unit entity (BU-E) approver, then HRIS." Create a requisition adds the hiring manager, the Central Recruiting approval group, and the Central Finance approval group (when there is more than one opening). PEBC is added as the team that runs pre-employment checks.
- Tracking approvals: courses now send you to Created by Me to track what you submitted. The notifications bell is mentioned only for approvers.
- Before you submit: anything that affects pay needs its supporting documents attached.
- Terms: Work Unit, System Person Type, End Assignment (instead of "terminate" for one of several assignments), and "working at home".
- Owners: course owners now match the review, and all of them are teams. The Who owns what table on the What changed page lists every owner.
- Job aids: the job aid is collapsed under "Show the job aid" and is described as the same steps in a print format, not new content. Printing still opens it. The detailed job aid steps now match the edited course steps.
- Completion: if you go back to the HCM Academy page with the browser's Back button, a course you just finished now shows as complete right away (the page re-reads progress).

**Assessments**
- Pre Q3 now asks about one thing: a requisition is created from an existing position, and an accurate, approved position must be in place before the requisition can be approved to post.
- Pre Q10 now asks about FLSA status (exempt or non-exempt) instead of pay frequency.
- Pre Q4 (sign-on bonus) now matches the courses: the HCM includes it as individual compensation on the pending worker conversion.
- Final assessment: approval tracking is Created by Me. The cutoff explanation no longer names the 18th. The memo question says the position can't be created without the memo.
- Results now list each missed question and the answer given. The pre-assessment also shows the right answer. The final does not, so a retake still tests what you know.

**HCM Academy page**
- Compensation Memo now sits after the two Job Architecture courses and before Create a position (Position Management now has 5 topics, Hiring has 14).
- Hiring scenarios by worker type stay in topic 01. Student Workers opens its course directly, and the rows without a course yet are shown as coming soon. Nothing jumps to topic 06.
- The parked leave course is renamed "Differences in processing leaves for Exempt vs Non-Exempt employees".

**Sections**: every section in the PDF was applied to course text, watch-outs, knowledge checks, and Before you submit. The full list is in `tools/feedback_dec03.py`, grouped by section.

## Not done here: needs a decision or someone else

**Videos (needs a re-record; cost decision).** The PDF has 88 timestamped notes on the narrated videos. The course text now has these changes, but the narration and screens in the videos still have the old wording until they are re-recorded. Notes by course:

| Course | Timestamped notes |
|---|---|
| What is an HCM? | 6 |
| Oracle HCM structure and data integrity | 10 |
| Working in Oracle HCM | 3 |
| The Shared Administrative Calendar | 5 |
| FERPA Tutorial for Staff | 1 |
| Worker types, classification, and required checks | 5 |
| Create a position | 9 |
| Compensation Memo | 2 |
| Create a requisition | 15 |
| Background checks | 7 |
| Convert a pending worker | 15 |
| Rehires and eligibility for rehire | 3 |
| Hiring scenarios by worker type | 6 |
| UKG time cards | 1 |

Also from the general recommendations:
- **Subtitles** and a faster pace. These need caption files (or burned-in captions) and a playback speed control. Both come with the re-record.
- **Anonymize names, pay, and personal information** in the videos. This needs new screen recordings or blurred frames.
- **Side bar job aid** next to the video was the other option the reviewer offered. This update collapses the job aid instead. A side bar layout is a larger page redesign.

**Oracle enhancement (not course content).** A review step in the transaction that recaps every entry, with a before/after, and feeds the HRIS transaction review. Send this to the Oracle enhancement list.

**Open items to confirm**
- Compensation: whether grades in Oracle are used today or grading is done outside Oracle; how VTS roles fit the job architecture; how to handle a memo range that is above the department's budget.
- HRIS: which position fields sync to incumbents; whether Contingent Worker is still used; whether UKG uses the same area of responsibility rules as Oracle for HCMs.
- Payroll: whether the retro process picks up late individual compensation entered in the right period; when the new watch list form replaces emailing the payroll inbox; the semi-monthly exempt states and timing.
- I-9: whether affiliates who will not be on campus need an I-9.
- Action reason guide: the PDF links a copy in a personal OneDrive. Add a link once there is a shared team location for it.
