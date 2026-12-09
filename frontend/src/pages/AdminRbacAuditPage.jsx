import React, { useEffect, useState } from "react";
import { auditApi, rbacApi } from "../services/endpoints";

export default function AdminRbacAuditPage() {
  const [roles, setRoles] = useState([]);
  const [logs, setLogs] = useState([]);

  useEffect(() => {
    rbacApi.listRoles().then((r) => setRoles(r.data || [])).catch(() => {});
    auditApi.logs().then((r) => setLogs(r.data.results || r.data || [])).catch(() => {});
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">RBAC Roles &amp; Security Audit Logs</h1>
        <p className="text-sm text-legal-muted">7-role permission matrix and immutable system activity trail.</p>
      </div>

      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
        {roles.map((r) => (
          <div key={r.id} className="legal-card p-5">
            <h3 className="font-serif font-bold text-legal-green">{r.display_name}</h3>
            <p className="text-xs text-legal-muted mt-1">{r.description}</p>
            <p className="mt-3 text-xs font-semibold text-legal-goldDark">{r.permission_codenames?.length || 0} Permissions Granted</p>
          </div>
        ))}
      </div>

      <div className="legal-card p-6">
        <h2 className="font-serif font-bold text-lg text-legal-green mb-4">Recent Audit Trail</h2>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead className="bg-legal-sand uppercase text-legal-muted">
              <tr>
                <th className="px-3 py-2">Timestamp</th>
                <th className="px-3 py-2">Actor</th>
                <th className="px-3 py-2">Action</th>
                <th className="px-3 py-2">Resource</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-legal-border">
              {logs.slice(0, 15).map((log) => (
                <tr key={log.id}>
                  <td className="px-3 py-2 font-mono">{new Date(log.created_at).toLocaleString()}</td>
                  <td className="px-3 py-2">{log.actor_email || "System"}</td>
                  <td className="px-3 py-2 font-semibold text-legal-green">{log.action}</td>
                  <td className="px-3 py-2">{log.resource_type} ({log.resource_id})</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
