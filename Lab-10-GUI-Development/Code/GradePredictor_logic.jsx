// Excerpt from Lab 10, section 3.5 (not a complete app)
const Assessment = () => {
  const [fin, setFin] = useState(80);
  const rows = courses.map((c) => { const total = c.sess * 0.5 + fin * 0.5; return { c, total, g: gp(total) }; });
  const sgpa = rows.reduce((s, r) => s + r.g * r.c.credits, 0) / rows.reduce((s, r) => s + r.c.credits, 0);
  const sem = 21;
  const cgpa = (student.cgpa * student.credits + sgpa * sem) / (student.credits + sem);
