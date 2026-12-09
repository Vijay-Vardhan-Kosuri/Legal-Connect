import React, { useEffect, useState } from "react";
import { Gavel, Plus } from "lucide-react";
import { casesApi, hearingsApi } from "../services/endpoints";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import StatusBadge from "../components/StatusBadge";
import { ROLES } from "../utils/rbac";

export default function CalendarPage() {
  const { user } = useAuth();
  const { addToast } = useToast();
  const [hearings, setHearings] = useState([]);
  const [cases, setCases] = useState([]);
  const [form, setForm] = useState({ case: "", title: "", hearing_date: "", hearing_time: "11:00", court_name: "" });

  const load = () => {
    hearingsApi.list().then((r) => setHearings(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    load();
    casesApi.list().then((r) => {
      const list = r.data.results || r.data || [];
      setCases(list);
      if (list[0]) setForm((p) => ({ ...p, case: list[0].id }));
    }).catch(() => {});
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await hearingsApi.create(form);
      addToast("Court hearing scheduled");
      setForm((p) => ({ ...p, title: "", court_name: "" }));
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to schedule hearing", "error");
    }
  };

  const canSchedule = [ROLES.LAWYER, ROLES.LEGAL_ASSISTANT, ROLES.ADMIN, ROLES.SUPER_ADMIN].includes(user?.role_name);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Hearings &amp; Court Calendar</h1>
        <p className="text-sm text-legal-muted">Upcoming court dates, bench assignments, and deadlines.</p>
      </div>

      {canSchedule && (
        <form onSubmit={handleCreate} className="legal-card p-5 grid sm:grid-cols-6 gap-3 items-end">
          <select value={form.case} onChange={(e) => setForm({ ...form, case: e.target.value })} className="input-field" required>
            {cases.map((c) => <option key={c.id} value={c.id}>{c.case_number}</option>)}
          </select>
          <input required placeholder="Hearing Title" value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} className="input-field" />
          <input required type="date" value={form.hearing_date} onChange={(e) => setForm({ ...form, hearing_date: e.target.value })} className="input-field" />
          <input required type="time" value={form.hearing_time} onChange={(e) => setForm({ ...form, hearing_time: e.target.value })} className="input-field" />
          <input required placeholder="Court Name" value={form.court_name} onChange={(e) => setForm({ ...form, court_name: e.target.value })} className="input-field" />
          <button type="submit" className="btn-primary"><Plus className="w-4 h-4" /> Schedule</button>
        </form>
      )}

      <div className="grid md:grid-cols-2 gap-4">
        {hearings.map((h) => (
          <div key={h.id} className="legal-card p-5 flex items-start justify-between gap-4">
            <div className="flex items-start gap-3">
              <div className="p-2.5 rounded-lg bg-legal-gold/15 text-legal-goldDark">
                <Gavel className="w-5 h-5" />
              </div>
              <div>
                <h3 className="font-semibold text-legal-ink">{h.title}</h3>
                <p className="text-xs text-legal-muted">{h.case_number} • {h.court_name} {h.courtroom && `(${h.courtroom})`}</p>
                <p className="text-xs font-medium text-legal-green mt-1">{h.hearing_date} at {h.hearing_time}</p>
              </div>
            </div>
            <StatusBadge status={h.status} />
          </div>
        ))}
      </div>
    </div>
  );
}
