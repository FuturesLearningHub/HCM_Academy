"""Narration timing, academy-wide pass of Dec 21, 2026 (owner note: "review timing to ensure that slide audio entrances
match up with the slide being shown; sometimes it will start talking about the next section and have a delay on actually
showing it").

Every clip of every video was transcribed and compared with its script line. In the videos below, some clips were cut a
sentence off: a step began with the end of the previous step's line, or ended with the start of the next one, so the voice
ran ahead of the screen. Those clips were re-cut on word timings so each step's audio holds exactly its own line.
Off-cycle payment: the state deadlines card now comes in on "For example, California", not after the line ends.
"""
CHANGED_ON = "Dec 21, 2026"
SCENES = ['absence-records', 'add-document-record', 'additional-compensation', 'background-checks', 'change-working-hours', 'convert-pending-worker', 'create-position', 'create-requisition', 'direct-reports', 'early-faculty-hire', 'emeritus', 'employee-vs-contractor', 'enter-edit-costing', 'exempt-time-off', 'ferdc', 'ferpa-for-staff', 'fmla-tmla-transactions', 'hire-faculty', 'job-architecture-oracle', 'leave-status-updates', 'off-cycle-payment', 'reporting-301', 'service-free-stipend', 'shared-calendar', 'student-expense-only', 'student-hiring-process', 'ukg-time-cards', 'union-employees', 'voluntary-termination', 'what-is-an-hcm', 'what-to-attach', 'who-owns-what']
NOTES = {s: "Narration timing: each step's audio now starts and ends with its own step, so the voice no longer runs ahead of the screen." for s in SCENES}
NOTES["off-cycle-payment"] = "Narration timing: the state deadlines card now appears as the narration names the states."
