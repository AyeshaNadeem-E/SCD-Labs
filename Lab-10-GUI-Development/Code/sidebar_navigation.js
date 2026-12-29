// Excerpt from Lab 10, section 3.1 (not a complete app)
const NAV = [
  { id: "dashboard", label: "Dashboard", tk: "dashboard", icon: "dashboard" },
  { id: "course", label: "Course", tk: "course", icon: "book" },
  { id: "g-exam", label: "Exam", tk: "exam", icon: "grad", children: [
    { id: "assessment", label: "Assessment Result" }, { id: "seating", label: "Exam Seating Plan" },
    { id: "online-exam", label: "Online Exam" }, { id: "transcript", label: "Student Unofficial Transcript" },
    { id: "admit", label: "Print Admit Card" }, { id: "lab-admit", label: "Print Lab Admit Card" } ] },
  { id: "g-fee", label: "Fee", tk: "fee", icon: "wallet", children: [
    { id: "ledger", label: "My General Ledger" }, { id: "advance", label: "Student Advance Fee" } ] },
  { id: "g-general", label: "General", tk: "general", icon: "users", children: [
    { id: "timetable", label: "Time Table" }, { id: "todo", label: "Todo List" }, { id: "attendance", label: "Attendance" },
    { id: "communication", label: "New Communication" }, { id: "roadmap", label: "Road Map" }, { id: "workflow", label: "Work Flow" },
    { id: "password", label: "Change Password" }, { id: "plo", label: "Student Program Outcome (PLO) Attainment" } ] },
  { id: "g-reg", label: "Registration", tk: "registration", icon: "userplus", children: [
    { id: "register", label: "Register Online (For Regular)" } ] },
  { id: "complaints", label: "Complaints", tk: "complaints", icon: "msg" },
  { id: "security", label: "Security & Login Activity", tk: "security", icon: "shield" },
];
