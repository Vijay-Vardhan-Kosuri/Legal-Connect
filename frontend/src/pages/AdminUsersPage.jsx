import React, { useEffect, useState } from "react";
import { authApi } from "../services/endpoints";
import { useToast } from "../context/ToastContext";
import StatusBadge from "../components/StatusBadge";

export default function AdminUsersPage() {
  const { addToast } = useToast();
  const [users, setUsers] = useState([]);

  const load = () => {
    authApi.listUsers().then((r) => setUsers(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    load();
  }, []);

  const toggleSuspend = async (u) => {
    try {
      if (u.is_suspended) {
        await authApi.activateUser(u.id);
        addToast("User activated");
      } else {
        await authApi.suspendUser(u.id, "Suspended by administrator");
        addToast("User suspended");
      }
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Action failed", "error");
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">User Management</h1>
        <p className="text-sm text-legal-muted">Manage enterprise accounts, roles, and account status.</p>
      </div>

      <div className="legal-card overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-legal-sand text-xs uppercase text-legal-muted">
            <tr>
              <th className="px-4 py-3">User</th>
              <th className="px-4 py-3">Role</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-legal-border">
            {users.map((u) => (
              <tr key={u.id}>
                <td className="px-4 py-3">
                  <p className="font-semibold text-legal-ink">{u.full_name}</p>
                  <p className="text-xs text-legal-muted">{u.email}</p>
                </td>
                <td className="px-4 py-3 text-xs font-semibold text-legal-green">{u.role_display || u.role_name}</td>
                <td className="px-4 py-3"><StatusBadge status={u.is_suspended ? "REJECTED" : "ACTIVE"} /></td>
                <td className="px-4 py-3 text-right">
                  <button onClick={() => toggleSuspend(u)} className="text-xs font-semibold text-legal-green hover:underline">
                    {u.is_suspended ? "Activate" : "Suspend"}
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
