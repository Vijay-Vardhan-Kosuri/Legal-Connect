import React, { useEffect, useState } from "react";
import { Check, X } from "lucide-react";
import { lawyersApi } from "../services/endpoints";
import { useToast } from "../context/ToastContext";
import StatusBadge from "../components/StatusBadge";

export default function AdminVerificationsPage() {
  const { addToast } = useToast();
  const [lawyers, setLawyers] = useState([]);

  const load = () => {
    lawyersApi.list({ include_all: "true" }).then((r) => setLawyers(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    load();
  }, []);

  const handleVerify = async (id, status) => {
    await lawyersApi.verify(id, { status, notes: `Reviewed by admin (${status})` });
    addToast(`Lawyer ${status.toLowerCase()}`);
    load();
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Lawyer Credential Verification</h1>
        <p className="text-sm text-legal-muted">Review Bar Council registrations and approve advocate profiles.</p>
      </div>

      <div className="legal-card overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-legal-sand text-xs uppercase text-legal-muted">
            <tr>
              <th className="px-4 py-3">Advocate</th>
              <th className="px-4 py-3">Bar Reg #</th>
              <th className="px-4 py-3">City</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3 text-right">Decision</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-legal-border">
            {lawyers.map((l) => (
              <tr key={l.id}>
                <td className="px-4 py-3 font-semibold">{l.full_name}</td>
                <td className="px-4 py-3 font-mono text-xs">{l.bar_registration_number}</td>
                <td className="px-4 py-3 text-xs">{l.city}</td>
                <td className="px-4 py-3"><StatusBadge status={l.verification_status} /></td>
                <td className="px-4 py-3 text-right space-x-2">
                  <button onClick={() => handleVerify(l.id, "APPROVED")} className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 hover:underline">
                    <Check className="w-3.5 h-3.5" /> Approve
                  </button>
                  <button onClick={() => handleVerify(l.id, "REJECTED")} className="inline-flex items-center gap-1 text-xs font-semibold text-red-700 hover:underline">
                    <X className="w-3.5 h-3.5" /> Reject
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
