// Excerpt from Lab 10, section 3.4 (not a complete app)
const Attendance = () => {
  const [code, setCode] = useState("CS-402");
  const base = courses.find((c) => c.code === code);
  const [att, setAtt] = useState(base.att[0]);
  const [held, setHeld] = useState(base.att[1]);
  const [target, setTarget] = useState(75);
  const pick = (c) => { setCode(c); const b = courses.find((x) => x.code === c); setAtt(b.att[0]); setHeld(b.att[1]); };
  const A = Math.max(0, +att || 0), T = Math.max(A, +held || 0), g = Math.min(99, Math.max(1, +target || 75)) / 100;
  const pct = T ? (A / T) * 100 : 0;
  // Classes needed in a row: (A + n) / (T + n) >= g  =>  n >= (g*T - A) / (1 - g)
  const need = A / T < g ? Math.ceil((g * T - A) / (1 - g) - 1e-9) : 0;
  const canMiss = A / T >= g ? Math.floor(A / g - T + 1e-9) : 0;
