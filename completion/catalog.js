/* HCM Academy in Oracle Learning: the Specialization's sections and courses, from docs/Oracle_Specialization_Build.md.
   Each course carries its code in Keywords (HCMA-ORA-SNN). The report page uses this list for titles and sections, and
   counts any other HCMA-ORA code it finds in the file too, so a course added later still counts.
   Edit here when a course is added or retitled. */
window.HCMA_CATALOG = {
  pass: 80,
  pre: { code: 'PRE', title: 'HCM Academy Pre-Assessment' },
  post: { code: 'POST', title: 'HCM Academy Post-Assessment' },
  sections: [
    { n: 1, name: 'HCM Foundations', short: 'Foundations' },
    { n: 2, name: 'Hiring & Position Management', short: 'Hiring' },
    { n: 3, name: 'Special Employee Populations', short: 'Special' },
    { n: 4, name: 'Payroll & Compensation', short: 'Pay' },
    { n: 5, name: 'Employee Changes', short: 'Changes' },
    { n: 6, name: 'Leave Administration', short: 'Leave' },
    { n: 7, name: 'Costing, Records, & Reporting', short: 'Costing' }
  ],
  courses: [
    ['101', 'Find a person, read the record, and track your approvals', 9],
    ['201', 'Job architecture, part 2', 4],
    ['202', 'Create a position', 11],
    ['203', 'Update a position', 6],
    ['204', 'Create a requisition', 11],
    ['205', 'Convert a pending worker', 10],
    ['206', 'Rehires and eligibility', 5],
    ['301', 'Hire student workers', 6],
    ['308', 'Set up Student Expense Only', 8],
    ['309', 'Hire a faculty member', 14],
    ['302', 'Early faculty hire', 9],
    ['303', 'Faculty early retirement (FERDC)', 8],
    ['304', 'FERDC to Emeritus', 6],
    ['305', 'Change student and faculty assignments', 6],
    ['306', 'Add a non-worker', 8],
    ['307', 'Add an assignment, or a work relationship', 10],
    ['401', 'Add a one-time payment', 6],
    ['402', 'Add a staff supplement', 8],
    ['403', 'Process grossed-up additional compensation', 6],
    ['404', 'Request an off-cycle payment or a watch list item', 9],
    ['501', 'Change an assignment', 8],
    ['502', 'Change working hours', 6],
    ['503', 'Move direct reports', 7],
    ['504', 'Change salary', 8],
    ['505', 'Promote an employee', 6],
    ['506', 'Transfer or promote, with or without a requisition', 7],
    ['507', 'Voluntary termination', 8],
    ['508', 'Involuntary termination (misconduct)', 7],
    ['509', 'Reduction in force', 7],
    ['510', 'End one job, or end employment', 8],
    ['601', 'Follow a leave request through approval', 6],
    ['602', 'Enter FMLA and TMLA leave correctly', 7],
    ['603', 'Manage exempt time off', 5],
    ['701', 'Costing: what it is, why it matters, and when to update it', 15],
    ['702', 'Enter costing for a person', 12],
    ['703', 'Add a document record', 7],
    ['704', 'Run the reports your area needs', 9],
    ['705', 'Filter, schedule, and export your reports', 6],
    ['706', 'Build your own analysis', 8]
  ].map(function (c) { return { code: c[0], title: c[1], min: c[2], sec: +c[0].charAt(0) }; })
};
