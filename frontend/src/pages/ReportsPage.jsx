import React, { useEffect, useState } from "react";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from "recharts";
import { useAuth } from "../context/AuthContext";
import { analyticsApi } from "../services/endpoints";
import { ROLES } from "../utils/rbac";

export default function ReportsPage() {
  const { user } = useAuth();
  const [data, setData] = useState(null);

  useEffect(() => {
    const role = user?.role_name;
    if (role === ROLES.FINANCE_MANAGER) {
      analyticsApi.finance().then((r) => setData(r.data)).catch(() => {});
    } else if (role === ROLES.LAWYER) {
      analyticsApi.lawyer().then((r) => setData(r.data)).catch(() => {});
    } else {
      analyticsApi.admin().then((r) => setData(r.data)).catch(() => {});
    }
  }, [user]);

  const metrics = data
    ? Object.entries(data)
        .filter(([, v]) => typeof v === "number")
        .map(([k, v]) => ({ name: k.replaceAll("_", " "), value: v }))
    : [];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Analytics &amp; Operational Reports</h1>
        <p className="text-sm text-legal-muted">Real-time metrics scoped to your RBAC permissions.</p>
      </div>

      <div className="legal-card p-6">
        <div className="h-80">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={metrics}>
              <CartesianGrid strokeDasharray="3 3" stroke="#E4DDD0" />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip />
              <Bar dataKey="value" fill="#C5A059" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
