// Excerpt from Lab 10, section 3.2 (not a complete app)
function aiReply(q) {
  const s = q.toLowerCase();
  if (/(salam|assalam|hello|\bhi\b|\bhey\b)/.test(s)) return "Wa Alaikum Assalam Ayesha! CGPA, fee, attendance ya courses ke baare mein poochein.";
  if (/cgpa|gpa/.test(s)) return "Aapka CGPA 3.00 hai. Excellent! 🎉";
  if (/fee|due|challan|balance|payment/.test(s)) return "Due date: 30 Nov 2025. Balance Rs 225,280.";
  if (/attend|hazri|haziri|present/.test(s)) return "Overall 90.14%. Info Security 74% — dhyan dein! ⚠";
  if (/course|subject|register|paper/.test(s)) return "7 courses including Data Warehousing, Information Security.";
  if (/credit|degree|graduat/.test(s)) return "96/128 credits complete hain. 32 credits baqi hain (75% done).";
  if (/time ?table|schedule|class|lecture|aaj|today/.test(s)) return "Aaj ki classes: Software Engineering 09:00–10:30 (Room C-302) aur Operating Systems 11:00–12:30 (Room A-105).";
  return null;
}
