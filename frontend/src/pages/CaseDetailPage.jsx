import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { casesApi } from "../services/endpoints";
import { useToast } from "../context/ToastContext";
import StatusBadge from "../components/StatusBadge";

export default function CaseDetailPage() {
  const { id } = useParams();
  const { addToast } = useToast();
  const [caseItem, setCaseItem] = useState(null);
  const [notes, setNotes] = useState([]);
  const [noteForm, setNoteForm] = useState({ title: "", content: "" });
  const [newStatus, setNewStatus] = useState("");

  const load = () => {
    casesApi.get(id).then((r) => {
      setCaseItem(r.data);
      setNewStatus(r.data.status);
    });
    casesApi.notes(id).then((r) => setNotes(r.data || [])).catch(() => {});
  };

  useEffect(() => {
    load();
  }, [id]);

  const handleStatusUpdate = async () => {
    try {
      await casesApi.updateStatus(id, { status: newStatus, summary: `Updated status to ${newStatus}` });
      addToast("Case status updated");
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Update failed", "error");
    }
  };

  const handleAddNote = async (e) => {
    e.preventDefault();
    try {
      await casesApi.addNote(id, noteForm);
      setNoteForm({ title: "", content: "" });
      addToast("Case note added");
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Failed to add note", "error");
    }
  };

  if (!caseItem) return <div className="p-8 text-sm text-legal-muted">Loading case record...</div>;

  return (
    <div className="space-y-6">
      <div className="legal-card p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <span className="font-mono text-xs font-bold text-legal-goldDark">{caseItem.case_number}</span>
            <h1 className="text-2xl font-serif font-bold text-legal-green mt-1">{caseItem.title}</h1>
            <p className="text-xs text-legal-muted mt-1">{caseItem.category_name} • {caseItem.court_name || "Court TBD"}</p>
          </div>
          <div className="flex items-center gap-2">
            <StatusBadge status={caseItem.priority} />
            <StatusBadge status={caseItem.status} />
          </div>
        </div>
        <p className="mt-4 text-sm text-legal-ink">{caseItem.description}</p>
        <div className="mt-4 pt-4 border-t border-legal-border flex flex-wrap items-center gap-3">
          <select value={newStatus} onChange={(e) => setNewStatus(e.target.value)} className="input-field w-48">
            {["REGISTERED", "UNDER_REVIEW", "ACTIVE", "PENDING_HEARING", "AWAITING_DOCUMENTS", "RESOLVED", "CLOSED", "ARCHIVED"].map((s) => (
              <option key={s} value={s}>{s.replaceAll("_", " ")}</option>
            ))}
          </select>
          <button onClick={handleStatusUpdate} className="btn-primary">Update Status</button>
        </div>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="legal-card p-6 space-y-4">
          <h2 className="font-serif font-bold text-lg text-legal-green">Case Notes</h2>
          <form onSubmit={handleAddNote} className="space-y-2">
            <input required placeholder="Note title" value={noteForm.title} onChange={(e) => setNoteForm({ ...noteForm, title: e.target.value })} className="input-field" />
            <textarea required rows={2} placeholder="Write a case update or observation..." value={noteForm.content} onChange={(e) => setNoteForm({ ...noteForm, content: e.target.value })} className="input-field" />
            <button type="submit" className="btn-gold text-xs">Add Note</button>
          </form>
          <div className="space-y-2.5 pt-2">
            {notes.map((n) => (
              <div key={n.id} className="p-3 rounded-lg bg-legal-cream border border-legal-border">
                <p className="text-sm font-semibold">{n.title}</p>
                <p className="text-xs text-legal-muted mt-1">{n.content}</p>
                <p className="text-[11px] text-legal-muted mt-1">By {n.author_name}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="legal-card p-6 space-y-4">
          <h2 className="font-serif font-bold text-lg text-legal-green">Progress Timeline</h2>
          <div className="space-y-3">
            {caseItem.updates?.map((u) => (
              <div key={u.id} className="p-3 rounded-lg bg-legal-sand/50 border border-legal-border text-xs">
                <p className="font-semibold text-legal-ink">{u.summary}</p>
                <p className="text-legal-muted mt-0.5">Status: {u.new_status} • By {u.updated_by_name}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
