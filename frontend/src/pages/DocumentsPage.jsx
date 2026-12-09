import React, { useEffect, useState } from "react";
import { Download, FileText, Upload } from "lucide-react";
import { casesApi, documentsApi } from "../services/endpoints";
import { useToast } from "../context/ToastContext";

export default function DocumentsPage() {
  const { addToast } = useToast();
  const [docs, setDocs] = useState([]);
  const [cases, setCases] = useState([]);
  const [form, setForm] = useState({ case: "", title: "", category: "EVIDENCE", file: null });

  const load = () => {
    documentsApi.list().then((r) => setDocs(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    casesApi.list().then((r) => {
      const list = r.data.results || r.data || [];
      setCases(list);
      if (list[0]) setForm((p) => ({ ...p, case: list[0].id }));
    }).catch(() => {});
    load();
  }, []);

  const handleUpload = async (e) => {
    e.preventDefault();
    const fd = new FormData();
    fd.append("case", form.case);
    fd.append("title", form.title);
    fd.append("category", form.category);
    if (form.file) fd.append("file", form.file);
    try {
      await documentsApi.upload(fd);
      addToast("Document uploaded securely");
      setForm((p) => ({ ...p, title: "", file: null }));
      load();
    } catch (err) {
      addToast(JSON.stringify(err.response?.data?.detail || "Upload failed"), "error");
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Confidential Document Vault</h1>
        <p className="text-sm text-legal-muted">Versioned legal documents with strict role-based download auditing.</p>
      </div>

      <form onSubmit={handleUpload} className="legal-card p-5 grid sm:grid-cols-5 gap-3 items-end">
        <div>
          <label className="block text-xs font-semibold mb-1">Case</label>
          <select value={form.case} onChange={(e) => setForm({ ...form, case: e.target.value })} className="input-field" required>
            {cases.map((c) => <option key={c.id} value={c.id}>{c.case_number}</option>)}
          </select>
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">Document Title</label>
          <input required value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} placeholder="e.g., Signed NDA" className="input-field" />
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">Category</label>
          <select value={form.category} onChange={(e) => setForm({ ...form, category: e.target.value })} className="input-field">
            {["AGREEMENT", "COURT_NOTICE", "EVIDENCE", "AFFIDAVIT", "CONTRACT", "LEGAL_NOTICE", "CASE_REPORT"].map((cat) => (
              <option key={cat} value={cat}>{cat.replaceAll("_", " ")}</option>
            ))}
          </select>
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">File</label>
          <input type="file" onChange={(e) => setForm({ ...form, file: e.target.files[0] })} className="text-xs" />
        </div>
        <button type="submit" className="btn-primary"><Upload className="w-4 h-4" /> Upload</button>
      </form>

      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
        {docs.map((doc) => (
          <div key={doc.id} className="legal-card p-5 flex flex-col justify-between">
            <div className="flex items-start gap-3">
              <div className="p-2.5 rounded-lg bg-legal-sand text-legal-green">
                <FileText className="w-5 h-5" />
              </div>
              <div>
                <h3 className="font-semibold text-sm text-legal-ink">{doc.title}</h3>
                <p className="text-xs text-legal-muted">{doc.case_number} • {doc.category} • v{doc.current_version}</p>
              </div>
            </div>
            <div className="mt-4 pt-3 border-t border-legal-border flex items-center justify-between text-xs">
              <span className="text-legal-muted">By {doc.uploaded_by_name}</span>
              <a href={documentsApi.downloadUrl(doc.id)} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 font-semibold text-legal-green hover:underline">
                <Download className="w-3.5 h-3.5" /> Download
              </a>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
