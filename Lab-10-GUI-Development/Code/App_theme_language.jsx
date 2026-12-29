// Excerpt from Lab 10, section 3.6 (not a complete app)
const isDark = theme ? theme === "dark" : window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  useEffect(() => { if (theme) document.documentElement.setAttribute("data-theme", theme); }, [theme]);
  useEffect(() => {
    document.documentElement.dir = lang === "ur" ? "rtl" : "ltr";
    document.documentElement.lang = lang;
  }, [lang]);
  useEffect(() => { const h = (e) => e.key === "Escape" && setSideOpen(false); document.addEventListener("keydown", h); return () => document.removeEventListener("keydown", h); }, []);
 
  const t = useCallback((k) => (I18N[lang] && I18N[lang][k]) || I18N.en[k] || k, [lang]);
  const toast = useCallback((m) => {
    setToastMsg(m); clearTimeout(timer.current); timer.current = setTimeout(() => setToastMsg(null), 3400);
  }, []);
  const go = useCallback((id) => {
    setPage(id); setSideOpen(false);
    const g = groupOf(id); if (g) setOpenGroups((o) => (o.includes(g.id) ? o : [...o, g.id]));
    if (id === "notifications") setUnread(false);
    window.scrollTo({ top: 0, behavior: "smooth" });
  }, []);
  const toggleGroup = (id) => setOpenGroups((o) => (o.includes(id) ? o.filter((x) => x !== id) : [...o, id]));
  const toggleTheme = () => { const n = isDark ? "light" : "dark"; setTheme(n); store.set("uit-theme", n); };
  const toggleLang = () => { const n = lang === "en" ? "ur" : "en"; setLang(n); store.set("uit-lang", n); };
