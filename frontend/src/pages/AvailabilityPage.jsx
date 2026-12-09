import React, { useEffect, useState } from "react";
import { Trash2, Plus } from "lucide-react";
import { appointmentsApi } from "../services/endpoints";
import { useToast } from "../context/ToastContext";

const DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

export default function AvailabilityPage() {
  const { addToast } = useToast();
  const [slots, setSlots] = useState([]);
  const [form, setForm] = useState({ day_of_week: 0, start_time: "10:00", end_time: "13:00", slot_duration_minutes: 30 });

  const load = () => {
    appointmentsApi.availability().then((r) => setSlots(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    load();
  }, []);

  const handleAdd = async (e) => {
    e.preventDefault();
    try {
      await appointmentsApi.createSlot({ ...form, day_of_week: Number(form.day_of_week) });
      addToast("Availability slot added");
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Could not add slot", "error");
    }
  };

  const handleDelete = async (id) => {
    await appointmentsApi.deleteSlot(id);
    addToast("Slot removed");
    load();
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Availability Schedule</h1>
        <p className="text-sm text-legal-muted">Configure weekly consultation windows.</p>
      </div>

      <form onSubmit={handleAdd} className="legal-card p-5 grid sm:grid-cols-5 gap-3 items-end">
        <div>
          <label className="block text-xs font-semibold mb-1">Day</label>
          <select value={form.day_of_week} onChange={(e) => setForm({ ...form, day_of_week: e.target.value })} className="input-field">
            {DAYS.map((d, idx) => <option key={d} value={idx}>{d}</option>)}
          </select>
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">Start</label>
          <input type="time" value={form.start_time} onChange={(e) => setForm({ ...form, start_time: e.target.value })} className="input-field" />
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">End</label>
          <input type="time" value={form.end_time} onChange={(e) => setForm({ ...form, end_time: e.target.value })} className="input-field" />
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">Duration (mins)</label>
          <input type="number" value={form.slot_duration_minutes} onChange={(e) => setForm({ ...form, slot_duration_minutes: e.target.value })} className="input-field" />
        </div>
        <button type="submit" className="btn-primary"><Plus className="w-4 h-4" /> Add Window</button>
      </form>

      <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {slots.map((s) => (
          <div key={s.id} className="legal-card p-4 flex items-center justify-between">
            <div>
              <p className="font-semibold text-sm text-legal-green">{DAYS[s.day_of_week] ?? s.specific_date}</p>
              <p className="text-xs text-legal-muted">{s.start_time} – {s.end_time} ({s.slot_duration_minutes}m)</p>
              <p className="text-[11px] text-legal-muted mt-0.5">Adv. {s.lawyer_name}</p>
            </div>
            <button onClick={() => handleDelete(s.id)} className="p-2 text-red-600 hover:bg-red-50 rounded-lg">
              <Trash2 className="w-4 h-4" />
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
