import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from "recharts";
import { Briefcase, CalendarCheck, CreditCard, Scale, ShieldCheck, Users } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { analyticsApi, appointmentsApi, casesApi } from "../services/endpoints";
import StatCard from "../components/StatCard";
import StatusBadge from "../components/StatusBadge";
import { ROLES } from "../utils/rbac";

export default function DashboardPage() {
  const { user } = useAuth();
  const [stats, setStats] = useState({});
  const [appointments, setAppointments] = useState([]);
  const [cases, setCases] = useState([]);

  useEffect(() => {
    const role = user?.role_name;
    if (role === ROLES.SUPER_ADMIN || role === ROLES.ADMIN) {
      analyticsApi.admin().then((r) => setStats(r.data)).catch(() => {});
    } else if (role === ROLES.LAWYER) {
      analyticsApi.lawyer().then((r) => setStats(r.data)).catch(() => {});
    } else if (role === ROLES.FINANCE_MANAGER) {
      analyticsApi.finance().then((r) => setStats(r.data)).catch(() => {});
    } else if (role === ROLES.CLIENT) {
      analyticsApi.client().then((r) => setStats(r.data)).catch(() => {});
    }
    appointmentsApi.list().then((r) => setAppointments(r.data.results || r.data || [])).catch(() => {});
    if (role !== ROLES.RECEPTIONIST && role !== ROLES.FINANCE_MANAGER) {
      casesApi.list().then((r) => setCases(r.data.results || r.data || [])).catch(() => {});
    }
  }, [user]);

  const role = user?.role_name;
  const chartData =
    stats.cases_by_status?.map((c) => ({ name: c.status.replaceAll("_", " "), count: c.count })) ||
    stats.appointments_by_status?.map((a) => ({ name: a.status, count: a.count })) || [
      { name: "Appointments", count: appointments.length },
      { name: "Cases", count: cases.length },
    ];

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-serif font-bold text-legal-green">
            {user?.role_display || "Workspace"} Dashboard
          </h1>
          <p className="text-sm text-legal-muted">Live operational overview backed by LegalConnect records.</p>
        </div>
        <div className="flex gap-2">
          {role === ROLES.CLIENT && (
            <Link to="/lawyers" className="btn-primary">Book Consultation</Link>
          )}
          {(role === ROLES.LAWYER || role === ROLES.ADMIN || role === ROLES.SUPER_ADMIN) && (
            <Link to="/cases" className="btn-gold">Manage Cases</Link>
          )}
        </div>
      </div>

      {/* Role-specific KPI Cards */}
      {(role === ROLES.SUPER_ADMIN || role === ROLES.ADMIN) && (
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard title="Total Users" value={stats.total_users ?? 0} icon={Users} />
          <StatCard title="Verified Lawyers" value={stats.verified_lawyers ?? 0} subtitle={`${stats.pending_verifications ?? 0} pending`} icon={ShieldCheck} accent="gold" />
          <StatCard title="Active Cases" value={stats.active_cases ?? 0} subtitle={`${stats.completed_cases ?? 0} completed`} icon={Briefcase} />
          <StatCard title="Platform Revenue" value={`₹${stats.platform_revenue ?? 0}`} icon={CreditCard} accent="gold" />
        </div>
      )}

      {role === ROLES.LAWYER && (
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard title="Assigned Clients" value={stats.total_clients ?? 0} icon={Users} />
          <StatCard title="Upcoming Appointments" value={stats.upcoming_appointments ?? 0} icon={CalendarCheck} accent="gold" />
          <StatCard title="Active Cases" value={stats.active_cases ?? 0} icon={Briefcase} />
          <StatCard title="Total Earnings" value={`₹${stats.earnings ?? 0}`} subtitle={`★ ${stats.average_rating ?? 0} rating`} icon={CreditCard} accent="gold" />
        </div>
      )}

      {role === ROLES.CLIENT && (
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard title="Active Cases" value={stats.active_cases ?? 0} icon={Briefcase} />
          <StatCard title="Upcoming Appointments" value={stats.upcoming_appointments ?? 0} icon={CalendarCheck} accent="gold" />
          <StatCard title="Total Paid" value={`₹${stats.total_spent ?? 0}`} icon={CreditCard} />
          <StatCard title="Pending Invoices" value={stats.pending_invoices ?? 0} icon={Scale} accent="gold" />
        </div>
      )}

      {role === ROLES.FINANCE_MANAGER && (
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard title="Total Revenue" value={`₹${stats.total_revenue ?? 0}`} icon={CreditCard} />
          <StatCard title="Successful Txns" value={stats.successful_transactions ?? 0} icon={ShieldCheck} accent="gold" />
          <StatCard title="Total Refunded" value={`₹${stats.total_refunded ?? 0}`} icon={CreditCard} />
          <StatCard title="Outstanding Invoices" value={`₹${stats.outstanding_invoices_amount ?? 0}`} subtitle={`${stats.outstanding_invoices_count ?? 0} invoices`} icon={Briefcase} accent="gold" />
        </div>
      )}

      {(role === ROLES.LEGAL_ASSISTANT || role === ROLES.RECEPTIONIST) && (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          <StatCard title="Scheduled Appointments" value={appointments.length} icon={CalendarCheck} />
          {role === ROLES.LEGAL_ASSISTANT && <StatCard title="Assigned Cases" value={cases.length} icon={Briefcase} accent="gold" />}
          <StatCard title="Active Workspace" value="Operational" icon={ShieldCheck} />
        </div>
      )}

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="legal-card p-6">
          <h2 className="font-serif font-bold text-base text-legal-green mb-4">Activity Distribution</h2>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#E4DDD0" />
                <XAxis dataKey="name" tick={{ fontSize: 11 }} />
                <YAxis allowDecimals={false} tick={{ fontSize: 11 }} />
                <Tooltip />
                <Bar dataKey="count" fill="#14362B" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="legal-card p-6">
          <div className="flex items-center justify-between mb-4">
            <h2 className="font-serif font-bold text-base text-legal-green">Recent Appointments</h2>
            <Link to="/appointments" className="text-xs font-semibold text-legal-green hover:underline">View All</Link>
          </div>
          <div className="space-y-3">
            {appointments.slice(0, 5).map((apt) => (
              <div key={apt.id} className="flex items-center justify-between p-3 rounded-lg bg-legal-cream border border-legal-border">
                <div>
                  <p className="text-sm font-semibold text-legal-ink">{apt.appointment_number} — {apt.reason}</p>
                  <p className="text-xs text-legal-muted">
                    {apt.scheduled_date} at {apt.start_time} • Adv. {apt.lawyer_name}
                  </p>
                </div>
                <StatusBadge status={apt.status} />
              </div>
            ))}
            {appointments.length === 0 && <p className="text-xs text-legal-muted">No appointments recorded yet.</p>}
          </div>
        </div>
      </div>
    </div>
  );
}
