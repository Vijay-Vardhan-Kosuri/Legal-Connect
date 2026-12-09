import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Plus, Search } from "lucide-react";
import { casesApi } from "../services/endpoints";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import StatusBadge from "../components/StatusBadge";
import { ROLES } from "../utils/rbac";

export default function CasesPage() {
  const { user } = useAuth();
  const { addToast } = useToast();
  const [cases, setCases] = useState([]);
  const [categories, setCategories] = useState([]);
  const [search, setSearch] = useState("");
  const [showModal, setShowModal] = useState(false);
  const [newCase, setNewCase] = useState({ title: "", category: "", description: "", client: 1, priority: "MEDIUM", court_name: "" });

  const load = () => {
    casesApi.list(search ? { search } : {}).then((r) => setCases(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    casesApi.categories().then((r) => {
      const cats = r.data || [];
      setCategories(cats);
      if (cats[0]) setNewCase((p) => ({ ...p, category: cats[0].id }));
    }).catch(() => {});
    load();
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await casesApi.create(newCase);
      addToast("Legal case registered");
      setShowModal(false);
      load();
    } catch (err) {
      addToast(JSON.stringify(err.response?.data?.detail || "Could not create case"), "error");
    }
  };

  const canCreate = [ROLES.LAWYER, ROLES.ADMIN, ROLES.SUPER_ADMIN].includes(user?.role_name);

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-serif font-bold text-legal-green">Legal Case Management</h1>
          <p className="text-sm text-legal-muted">Track active matters, milestones, and confidential assignments.</p>
        </div>
        <div className="flex items-center gap-3">
          <div className="relative">
            <Search className="w-4 h-4 text-legal-muted absolute left-3 top-2.5" />
            <input value={search} onChange={(e) => setSearch(e.target.value)} onKeyDown={(e) => e.key === "Enter" && load()} placeholder="Search case # or title..." className="input-field pl-9 w-56" />
          </div>
          {canCreate && (
            <button onClick={() => setShowModal(true)} className="btn-primary">
              <Plus className="w-4 h-4" /> New Case
            </button>
          )}
        </div>
      </div>

      <div className="legal-card overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-legal-sand text-xs uppercase text-legal-muted">
            <tr>
              <th className="px-4 py-3">Case #</th>
              <th className="px-4 py-3">Title &amp; Category</th>
              <th className="px-4 py-3">Client / Counsel</th>
              <th className="px-4 py-3">Priority</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Progress</th>
              <th className="px-4 py-3 text-right">Details</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-legal-border">
            {cases.map((c) => (
              <tr key={c.id} className="hover:bg-legal-cream/60">
                <td className="px-4 py-3 font-mono text-xs font-semibold text-legal-green">{c.case_number}</td>
                <td className="px-4 py-3">
                  <p className="font-semibold text-legal-ink">{c.title}</p>
                  <p className="text-xs text-legal-muted">{c.category_name}</p>
                </td>
                <td className="px-4 py-3 text-xs">
                  <p>{c.client_name}</p>
                  <p className="text-legal-muted">Adv. {c.primary_lawyer_name || "Unassigned"}</p>
                </td>
                <td className="px-4 py-3"><StatusBadge status={c.priority} /></td>
                <td className="px-4 py-3"><StatusBadge status={c.status} /></td>
                <td className="px-4 py-3 text-xs font-semibold">{c.progress_percentage}%</td>
                <td className="px-4 py-3 text-right">
                  <Link to={`/cases/${c.id}`} className="text-xs font-semibold text-legal-green hover:underline">Open Case</Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div className="fixed inset-0 z-50 bg-black/40 flex items-center justify-center p-4">
          <div className="legal-card w-full max-w-lg p-6 space-y-4">
            <h2 className="font-serif font-bold text-lg text-legal-green">Register New Legal Case</h2>
            <form onSubmit={handleCreate} className="space-y-3">
              <input required placeholder="Case Title" value={newCase.title} onChange={(e) => setNewCase({ ...newCase, title: e.target.value })} className="input-field" />
              <div className="grid grid-cols-2 gap-3">
                <select value={newCase.category} onChange={(e) => setNewCase({ ...newCase, category: Number(e.target.value) })} className="input-field">
                  {categories.map((cat) => <option key={cat.id} value={cat.id}>{cat.name}</option>)}
                </select>
                <select value={newCase.priority} onChange={(e) => setNewCase({ ...newCase, priority: e.target.value })} className="input-field">
                  <option value="LOW">Low</option>
                  <option value="MEDIUM">Medium</option>
                  <option value="HIGH">High</option>
                  <option value="URGENT">Urgent</option>
                </select>
              </div>
              <input placeholder="Court Name" value={newCase.court_name} onChange={(e) => setNewCase({ ...newCase, court_name: e.target.value })} className="input-field" />
              <textarea required rows={3} placeholder="Case Description" value={newCase.description} onChange={(e) => setNewCase({ ...newCase, description: e.target.value })} className="input-field" />
              <div className="flex justify-end gap-2 pt-2">
                <button type="button" onClick={() => setShowModal(false)} className="btn-outline">Cancel</button>
                <button type="submit" className="btn-primary">Register Case</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
