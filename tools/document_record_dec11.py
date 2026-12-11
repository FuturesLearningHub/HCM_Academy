# Add a document record, rebuilt from the HCM recording "Add a Document Record in Oracle" (Dec 11, 2026).
# The recording files a Resignation Notice on a person's Document Records page in Vanderbilt's Oracle (TESTING environment).
# Answers from the course owner on the same day: a document record needs no approval (it saves when you submit);
# keep the type table and add Resignation Notice; keep the rules on leave records, final signed copies, the transaction's
# Document Records section, and the HR Consultant.
# apply(COURSES, VERIFY) runs after resignation_dec11 in tools/course_content.py. Rules: no em or en dashes; no individual names.

CHANGED_ON = "Dec 11, 2026"
SLUG = "add-document-record"
SOURCE = "HCM recording: Add a Document Record in Oracle, Dec 2026"
NOTES = {SLUG: ("Rebuilt from the HCM recording of filing a resignation notice in Vanderbilt's Oracle: Our Workforce > Show More > "
                "Document Records; search by name, business title, work email, or person number; Add; search the Document Type and "
                "follow the naming convention in its Description (Resignation Notice MM.DD.YY); Name and Issued On are required for "
                "that type; download a file from email before you upload it; no approval, the record saves when you submit. Resignation "
                "Notice added to the type table. New narrated explainer video and a picture for every step in the job aid.")}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Save the final signed copy to your computer.",
      "Before you open Oracle, save the final, signed document to your computer. If it came by email, download it first: "
      "dragging a file straight from an email into Oracle can give you an error."),
    s("Open Document Records and select the employee.",
      "On the Home page, go to Our Workforce. Under Quick Actions, select Show More, then Document Records under Document Records. "
      "Search by the person's name, business title, work email, or person number, then select them.",
      ["Our Workforce > Show More > Document Records > Document Records", "Search: name, business title, work email, or person number"]),
    s("Check what's on file, then select Add.",
      "The employee's Document Records page lists the documents already on file. If there are none, it says so. Select Add to "
      "open a New Document Record."),
    s("Document Type: search for the type and select it.",
      "Open the Document Type list and type part of the name to narrow it. For a resignation, type Resignation and select "
      "Resignation Notice (Category Employment, Subcategory Termination). See the table below for the other types."),
    s("Read the Description for the naming convention.",
      "Once you pick a type, Oracle shows its Country, Category, and Subcategory, and on many types a Description that says what "
      "the type is for and how to name it. For a Resignation Notice: Resignation Notice MM.DD.YY."),
    s("Name: follow the naming convention.",
      "Type the name exactly as the Description shows. For a resignation notice the employee gave on December 10, 2026: "
      "Resignation Notice 12.10.26. Consistent names make records easy to find and report on."),
    s("Issued On: the date the document was given.",
      "Pick the date the document was presented, or for a resignation, the day the employee gave notice. Which fields are required "
      "depends on the type: for a Resignation Notice, Name and Issued On are marked Required."),
    s("From Date and To Date: only when the type calls for them.",
      "These are the dates the document is valid. Set them for discipline, plans, interim pay, and reviews (see the table). Leave "
      "them blank for a Resignation Notice."),
    s("Issuing Comments are optional. Leave Context Value blank.",
      "Add a comment only if it helps someone reading the record later. Vanderbilt doesn't use Context Value."),
    s("Attach the final signed copy.",
      "In Attachments, drag the file into Drag and Drop, or select it to choose the file. Check that it shows under Attachments. "
      "Upload only the signed final version."),
    s("Select Submit.",
      "Submit saves the record. Document records don't go through approval."),
    s("Check the record in the employee's Document Records list.",
      "The new record shows in their Document Records list with its type and name. Open it if you need to check the attachment."),
]

INTRO = ["Signed documents belong in the employee's personnel file in Oracle, as document records. A document record is the file "
         "plus details about it: its type, name, and the dates it covers.",
         "HCMs upload employment agreements, written and final discipline letters, PIP documents, reclassification and compensation "
         "letters, and resignation letters or emails. Leave and accommodation records are stored elsewhere."]

USE_WHEN = ("You have a final, signed document to file: an employment agreement, a written or final discipline letter, a PIP document, "
            "a reclassification or compensation letter, or a resignation letter or email.")

RESIGN_ROW = ["Resignation Notice",
              "The employee's resignation letter or email (Category Employment, Subcategory Termination). Name: Resignation Notice "
              "MM.DD.YY, for example Resignation Notice 12.10.26. Issued On = the day they gave notice. Leave From and To Date blank."]

WATCH = ["Follow the naming convention in the type's Description.",
         "Download a file from email before you upload it. Dragging it straight from an email can give an error.",
         "Attach only the final signed copy.",
         "Do not upload medical or protected health information to Oracle Document Records.",
         "Questions about which type to use go to your HR Consultant.",
         "Open item: confirm the document type for employment agreements."]

QUIZ = [
    dict(q="An employee gave their resignation letter on December 10, 2026. What goes in Name?",
         o=["Resignation letter", "Resignation Notice 12.10.26", "Their last day"], a=1,
         why="Follow the naming convention in the type's Description: Resignation Notice MM.DD.YY."),
    dict(q="What is the Issued On date?",
         o=["The date you upload it", "The date the document was presented, or the day the employee gave notice", "The employee's hire date"], a=1,
         why="Issued On is the date the document was presented to the employee. For a resignation, it is the day they gave notice."),
    dict(q="The document came to you as an email attachment. What do you do before you upload it?",
         o=["Drag it straight from the email", "Download it to your computer first", "Forward it to HRIS"], a=1,
         why="Dragging a file straight from an email can give an error. Download it first, then upload it."),
    dict(q="You selected Submit. What happens next?",
         o=["It goes to HRIS for approval", "The record saves and shows in the employee's Document Records list", "Payroll reviews it"], a=1,
         why="Document records don't go through approval. Check the record in the employee's list."),
    dict(q="An employee's leave approval letter arrives. Does it go in Oracle Document Records?",
         o=["Yes, as a Compensation Letter", "No, leave and accommodation records are stored elsewhere", "Yes, as a Performance Review"], a=1,
         why="Leave and accommodation records are stored outside Oracle Document Records, and medical information never goes there."),
]

VIDEO = {"src": f"video/{SLUG}.mp4", "poster": f"video/{SLUG}.jpg", "title": "Adding a document record in Oracle HCM",
         "narrated": True, "kind": "sim"}
AID = "Adding a document record, step by step"
SIM = "Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM. Names are fictional."

def apply(courses, verify):
    c = {x["slug"]: x for x in courses}[SLUG]
    c.update(intro=INTRO, steps=STEPS, watch=WATCH, quiz=QUIZ, time="7 min", video=VIDEO, use_when=USE_WHEN)
    rows = [r for r in c["table"]["rows"] if r[0] != RESIGN_ROW[0]]
    c["table"]["rows"] = rows[:3] + [RESIGN_ROW] + rows[3:]
    c["sources"] = [SOURCE] + [x for x in c["sources"] if x != SOURCE]
    c["detailed"] = {"title": AID, "source": SIM,
                     "steps": [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]}
    verify[SLUG] = ["the Description and naming convention for each type in the table (only Resignation Notice was shown)",
                    "which fields each type marks Required",
                    "that a regular HCM (not a super-user) sees Our Workforce and Document Records under Show More"]
    return courses
