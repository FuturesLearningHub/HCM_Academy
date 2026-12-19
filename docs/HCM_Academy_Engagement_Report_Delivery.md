# Job Aid: Daily HCM Academy Engagement Report (Oracle email at 9 AM, saved to SharePoint)

**Owner:** HCM Academy (Learning Administrator) | **Last Updated:** Dec 18, 2026 | **Review Cadence:** After the first week of runs, then after each Oracle quarterly update

Every morning at 9:00 AM Central, Oracle emails you the HCM Academy Results report. A Power Automate flow then saves that file to the HCM SharePoint site, in a library named **Academy Engagement Report**. Each day's file is kept with its date, along with one "latest" copy. To update the leader dashboard, open the latest file on the completion dashboard's admin page.

```
Oracle OTBI agent (daily, 9:00 AM)
   ↓ email to you, with HCM_Academy_Results.csv attached
Power Automate flow (when that email arrives)
   ↓ saves the attachment
HCM SharePoint > Academy Engagement Report
   ↓ you download the latest file
Completion dashboard (/completion/admin/) > Publish for leaders
```

## Before you start
- **The report:** HCM Academy Results must already be built and saved in Shared Folders > Custom > HCM Academy. Build it with the completion report job aid (docs/Oracle_Specialization_Completion_Report_JobAid.md, Part 2) and test it once (Part 4).
- **Oracle access:** you need the right to create agents (scheduled reports) in OTBI. If **New > Agent** isn't on your catalog page, ask HRIS for the BI agent privilege.
- **Your email in Oracle:** Oracle sends the email to the address on your profile. Check it in Oracle: select your picture or name > **Settings and Actions** > **My Account** (or **Preferences**) > **Delivery Options**. Your Vanderbilt email should be there and marked as the default.
- **Power Automate:** sign in at make.powerautomate.com with your Vanderbilt Microsoft 365 account.
- **SharePoint:** you need permission to add a library to the HCM SharePoint site, or someone who can.
- **Labels may differ.** The menu names below follow standard Oracle OTBI and Power Automate. If Vanderbilt's screens use different labels, use the closest match.

**This report names employees.** It holds names, person numbers, departments, managers and scores. Send it only to your own email, and keep the SharePoint library restricted (Part 3). Store and share it only as Vanderbilt policy allows.

---

## Part 1: Make a copy of the report for the daily run (one time)
The daily file must be in the shape the completion dashboard reads best: one row per learner per course, as CSV.

1. In Oracle, open **Tools > Reports and Analytics** and select **Browse Catalog**.
2. Go to Shared Folders > Custom > HCM Academy and open **HCM Academy Results** to edit it.
3. Confirm these columns are on the Criteria tab:
   - Learner Name
   - Person Number
   - Business Unit
   - Department
   - Line Manager (if your Oracle has it)
   - Keywords
   - Learning Item Title
   - Enrollment Status
   - Enrollment Date (if your Oracle has it)
   - Completion Date
   - Score
   - Result
   - Final %

   The dashboard finds these by name, in any order.
4. **Save As** in the same folder, named **HCM Academy Results Daily**. Keeping a separate copy means later edits to the main report won't change the daily file.

## Part 2: Schedule the 9 AM email in Oracle (one time)
1. In the catalog, select **New > Agent**. In some versions you get the same screen from **More > Schedule** on HCM Academy Results Daily.
2. **General tab:**
   - **Run As:** yourself.
   - **Priority:** Normal.
3. **Schedule tab:**
   - **Frequency:** Daily, every 1 day.
   - **Start:** tomorrow's date, at **9:00:00 AM**.
   - **Time zone:** **(GMT-06:00) Central Time** (Chicago). Choose the named Central zone, not a fixed GMT offset, so the time stays 9:00 AM after daylight saving changes.
   - **End:** No end date.
4. **Condition tab:** **Use a condition**: off. The report then arrives every day, even when nothing changed. A missing email tells you something is wrong.
5. **Delivery Content tab:**
   - **Content:** **HCM Academy Results Daily**.
   - **Format:** **Data (CSV)**. CSV holds every row with no formatting, and it is what the dashboard reads most reliably. Use **Excel** if you'd rather open it in Excel first; the dashboard reads .xlsx too.
   - **Deliver as:** **Attachment**.
   - **Subject:** **HCM Academy Engagement Report**. Type it exactly: the Power Automate flow looks for it.
   - **Text:** "Daily HCM Academy results from Oracle. Confidential: names employees."
6. **Recipients tab:** add **yourself** only. Leave out distribution lists.
7. **Destinations tab:** **User destinations > Email**, plus **Home Page and Dashboard** if you want a copy in Oracle too.
8. **Save** the agent in My Folders, named **HCM Academy Engagement Report 9 AM**.
9. **Test it now:** with the agent open, select **Run Agent Now** (the run icon on the toolbar). Within a few minutes you should get the email, with the attachment.

**Write down the sender address** on that email, for example a no-reply address at oraclecloud.com. You need it in Part 4.

**If the attachment is missing or empty:** run HCM Academy Results Daily on its own and check that it returns rows. Agents run as the person in **Run As**, so the data security is yours.

## Part 3: Make the SharePoint library (one time)
1. Open the HCM SharePoint site.
2. Select **New > Document library**. Name it **Academy Engagement Report**.
3. **Restrict access:**
   1. In the library, select the gear icon > **Library settings** > **Permissions for this document library**.
   2. Select **Stop Inheriting Permissions**.
   3. Remove the groups that shouldn't see employee results. Keep only you, the HCM Academy owner, and anyone approved to see the data.
4. Optional: create two folders in the library, **Daily** for the dated files and **Latest** for the current file.

Note the site address, for example https://vanderbilt.sharepoint.com/sites/HCM. You need it in Part 4.

## Part 4: Build the Power Automate flow (one time)
1. At make.powerautomate.com, select **Create > Automated cloud flow**.
2. **Flow name:** HCM Academy Engagement Report to SharePoint.
3. **Trigger:** search for and select **When a new email arrives (V3)** (Office 365 Outlook), then select **Create**.
4. On the trigger, open the advanced options and set:
   - **Folder:** Inbox.
   - **From:** the Oracle sender address from Part 2.
   - **Subject Filter:** HCM Academy Engagement Report.
   - **Include Attachments:** Yes.
   - **Only with Attachments:** Yes.
5. **Add an action:** SharePoint > **Create file**.
   - **Site Address:** the HCM site from Part 3.
   - **Folder Path:** /Academy Engagement Report/Daily (or /Academy Engagement Report if you didn't make folders).
   - **File Name:** select **Expression** and paste the line below, then select **Add**. It names each day's file with the date, for example HCM_Academy_Engagement_2026-12-19.csv:
     ```
     concat('HCM_Academy_Engagement_', formatDateTime(convertFromUtc(utcNow(), 'Central Standard Time'), 'yyyy-MM-dd'), '.csv')
     ```
     If you chose Excel in Part 2, change '.csv' to '.xlsx'.
   - **File Content:** from the dynamic content list, select **Attachments Content**.

   Power Automate wraps the action in **Apply to each** (one pass per attachment). That is expected.
6. **Optional, a "latest" copy:** inside the same Apply to each, add a second **Create file**:
   - Folder Path: /Academy Engagement Report/Latest.
   - File Name: HCM_Academy_Engagement_latest.csv.
   - File Content: Attachments Content.

   It replaces the file each day. If your flow reports that the file already exists instead of replacing it, change this action to **Update file**, pointed at the latest file.
7. **Optional, keep your inbox tidy:** after Apply to each, add **Move email (V2)** (Office 365 Outlook), set **Message Id** to the trigger's Message Id, and choose a folder such as Inbox/HCM Academy Reports.
8. **Save** the flow.
9. **Test it:** select **Test > Manually**, then in Oracle run the agent again (**Run Agent Now**). Within a few minutes the flow run should show as succeeded, and the dated file should be in SharePoint.

**Get an alert if it fails:** in Power Automate, open the flow's details and confirm you are the owner. Power Automate emails the owner when a flow fails repeatedly. To hear sooner, add a co-owner, or check the flow's run history once a week.

## Part 5: Use the file each morning
1. Open the **Academy Engagement Report** library and download the latest file.
2. Open the completion dashboard's admin page, /completion/admin/, and open the file. The dashboard reads it in your browser. It is not uploaded anywhere.
3. To update what leaders see, select **Publish for leaders** and follow the steps on screen.
4. Delete the downloaded copy from your computer when you're done.

## Part 6: Keep it running
| When | What to do |
|---|---|
| No email by 9:30 AM | In Oracle, open the agent and check its last run (**Browse Catalog** > My Folders > the agent > **More > Agent Run History**, or the closest match). Rerun it with **Run Agent Now**. |
| Email arrived, but no file in SharePoint | Open the flow's run history in Power Automate. Check the subject and sender still match the trigger. If the run asked you to sign in again, reconnect the Outlook and SharePoint connections. |
| You change jobs or leave | The agent emails only you, and the flow runs on your account. Hand both to the next HCM Academy owner: they create their own agent (Part 2) and flow (Part 4). Then delete yours. |
| The report changes (new columns, new courses) | Edit HCM Academy Results Daily (Part 1). The agent and flow pick up the change at the next run. |
| How long to keep daily files | Agree on a retention period with the HCM Academy owner, for example 90 days. Set it with a SharePoint retention label on the library, or delete old files once a month. |

## Notes
- **Times:** the agent runs on Oracle's clock. Expect the email a few minutes after 9:00 AM, and later if Oracle is busy.
- **Large files:** a daily CSV for a few hundred learners and 59 courses is well under email limits. If the attachment grows past about 10 MB, switch the format to Excel, or ask HRIS about delivering to a shared location instead.
- **Why email, not a direct link:** Oracle agents deliver by email. Power Automate picks the file up from your mailbox, so no new connection to Oracle is needed.
- Related: docs/Oracle_Specialization_Completion_Report_JobAid.md (building the report, Part 5: Export and schedule) and docs/Oracle_Specialization_Setup_SCORM.md (Step 8: Reporting).
