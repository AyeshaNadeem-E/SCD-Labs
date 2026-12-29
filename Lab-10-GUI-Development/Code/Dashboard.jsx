// Excerpt from Lab 10, section 3.3 (not a complete app)
const Dashboard = ({ go, todos, setTodos }) => {
  const t = useT();
  const nudges = [
    { tone: "warn", icon: "alert", tag: "Attendance warning", text: "Your Info Security attendance is 74% — attend next class to stay above 75%!", cta: "See calculator", to: "attendance" },
    { tone: "bad", icon: "clock", tag: "Fee reminder", text: "Fee deadline is in 5 days. Pay now to avoid late charges.", cta: "Open ledger", to: "ledger" },
    { tone: "ok", icon: "award", tag: "Great progress", text: "Great job! Your CGPA improved by 0.15 this semester.", cta: "View results", to: "assessment" },
  ];
  return (
    <>
      <div className="page-head">
        <div>
          <h1>{t("greet")}, {student.first} 👋</h1>
          <p>{student.program} · {student.semester} · <span className="num">{student.id}</span></p>
        </div>
        <Badge tone="p" icon="sparkles">{t("smart")}</Badge>
      </div>
 
      <div className="nudges">
        {nudges.map((n, i) => (
          <div key={i} className={"nudge n-" + n.tone} style={{ animationDelay: i * 80 + "ms" }}>
            <span className="ni"><Icon n={n.icon} s={19} /></span>
            <div><div className="tag">{n.tag}</div><p>{n.text}</p><button className="linkish" onClick={() => go(n.to)}>{n.cta}</button></div>
          </div>
        ))}
      </div>
 
      <div className="stats">
        <StatCard tone="p" icon="award" label={t("cgpa")} value="3.00" sub="Out of 4.00 · Excellent" delay={0} />
        <StatCard tone="ok" icon="trend" label={t("attendance")} value="90.14%" sub="Above 75% ✓" bar={90.14} delay={70} />
        <StatCard tone="info" icon="book" label={t("regCourses")} value="7" sub="Current semester" delay={140} />
        <StatCard tone="bad" icon="wallet" label={t("feeBal")} value={money(student.fee)} sub={"Due " + student.due} delay={210}
                  action={<button className="btn btn-sm btn-white" onClick={() => go("ledger")}>{t("payNow")}</button>} />
      </div>
 
      <div className="dash">
        <div className="stack" style={{ gap: 24 }}>
          <CourseList go={go} />
          <LoginActivity go={go} />
        </div>
        <div className="stack" style={{ gap: 24 }}>
          <Card>
            <CardHead title={t("degree")} icon="grad" />
            <div className="row" style={{ gap: 20, flexWrap: "nowrap" }}>
              <Ring value={75} id="deg" size={132}><b className="num">75%</b><span>complete</span></Ring>
              <div style={{ minWidth: 0 }}>
                <div className="bold" style={{ fontSize: 17 }}>96/128 <span className="muted" style={{ fontWeight: 500, fontSize: 13 }}>credits done</span></div>
                <div className="muted" style={{ marginTop: 2 }}>32 remaining</div>
                <button className="btn btn-sm" style={{ marginTop: 12 }} onClick={() => go("audit")}>Open degree audit</button>
              </div>
            </div>
          </Card>
          <TodoWidget todos={todos} setTodos={setTodos} go={go} />
          <Notices />
        </div>
      </div>
    </>
  );
};
