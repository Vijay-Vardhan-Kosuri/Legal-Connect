import React, { useEffect, useState } from "react";
import { appointmentsApi, billingApi } from "../services/endpoints";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import StatusBadge from "../components/StatusBadge";
import { ROLES } from "../utils/rbac";

export default function AppointmentsPage() {
  const { user } = useAuth();
  const { addToast } = useToast();
  const [appointments, setAppointments] = useState([]);
  const [statusFilter, setStatusFilter] = useState("");

  const load = () => {
    const params = statusFilter ? { status: statusFilter } : {};
    appointmentsApi.list(params).then((r) => setAppointments(r.data.results || r.data || [])).catch(() => {});
  };

  useEffect(() => {
    load();
  }, [statusFilter]);

  const handleAction = async (fn, successMsg) => {
    try {
      await fn();
      addToast(successMsg);
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Action failed", "error");
    }
  };

  const handlePayNow = async (apt) => {
    try {
      const initRes = await billingApi.initiatePayment({ appointment: apt.id });
      const paymentId = initRes.data.payment.id;
      await billingApi.verifyPayment(paymentId, { simulate_test_success: true });
      addToast("Razorpay test payment verified & invoice generated!");
      load();
    } catch (err) {
      addToast(err.response?.data?.detail || "Payment failed", "error");
    }
  };

  const canManage = [ROLES.LAWYER, ROLES.RECEPTIONIST, ROLES.ADMIN, ROLES.SUPER_ADMIN].includes(user?.role_name);

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-serif font-bold text-legal-green">Appointments</h1>
          <p className="text-sm text-legal-muted">Manage consultation schedules, confirmations, and payments.</p>
        </div>
        <select value={statusFilter} onChange={(e) => setStatusFilter(e.target.value)} className="input-field w-48">
          <option value="">All Statuses</option>
          <option value="PENDING">Pending</option>
          <option value="CONFIRMED">Confirmed</option>
          <option value="COMPLETED">Completed</option>
          <option value="CANCELLED">Cancelled</option>
        </select>
      </div>

      <div className="legal-card overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-legal-sand text-xs uppercase text-legal-muted">
            <tr>
              <th className="px-4 py-3">Ref #</th>
              <th className="px-4 py-3">Client / Lawyer</th>
              <th className="px-4 py-3">Date &amp; Time</th>
              <th className="px-4 py-3">Mode</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Fee</th>
              <th className="px-4 py-3 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-legal-border">
            {appointments.map((apt) => (
              <tr key={apt.id} className="hover:bg-legal-cream/60">
                <td className="px-4 py-3 font-mono text-xs font-semibold">{apt.appointment_number}</td>
                <td className="px-4 py-3">
                  <p className="font-medium text-legal-ink">{apt.client_name}</p>
                  <p className="text-xs text-legal-muted">Adv. {apt.lawyer_name}</p>
                </td>
                <td className="px-4 py-3 text-xs">
                  <p className="font-medium">{apt.scheduled_date}</p>
                  <p className="text-legal-muted">{apt.start_time} - {apt.end_time}</p>
                </td>
                <td className="px-4 py-3 text-xs">{apt.consultation_type}</td>
                <td className="px-4 py-3"><StatusBadge status={apt.status} /></td>
                <td className="px-4 py-3 text-xs font-semibold">
                  ₹{apt.fee_amount} {apt.is_paid ? "(Paid)" : "(Unpaid)"}
                </td>
                <td className="px-4 py-3 text-right space-x-2">
                  {canManage && apt.status === "PENDING" && (
                    <>
                      <button onClick={() => handleAction(() => appointmentsApi.confirm(apt.id), "Appointment confirmed")} className="text-xs font-semibold text-emerald-700 hover:underline">Confirm</button>
                      <button onClick={() => handleAction(() => appointmentsApi.reject(apt.id, "Unavailable"), "Appointment rejected")} className="text-xs font-semibold text-red-700 hover:underline">Reject</button>
                    </>
                  )}
                  {user?.role_name === ROLES.LAWYER && apt.status === "CONFIRMED" && (
                    <button onClick={() => handleAction(() => appointmentsApi.complete(apt.id), "Marked completed")} className="text-xs font-semibold text-legal-green hover:underline">Complete</button>
                  )}
                  {!apt.is_paid && apt.status !== "CANCELLED" && apt.status !== "REJECTED" && (
                    <button onClick={() => handlePayNow(apt)} className="text-xs font-semibold text-legal-goldDark hover:underline">Pay (Test)</button>
                  )}
                  {["PENDING", "CONFIRMED"].includes(apt.status) && (
                    <button onClick={() => handleAction(() => appointmentsApi.cancel(apt.id, "Cancelled"), "Cancelled")} className="text-xs text-legal-muted hover:underline">Cancel</button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
