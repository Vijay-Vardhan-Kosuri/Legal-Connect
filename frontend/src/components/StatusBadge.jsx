import React from "react";

const VARIANT_STYLES = {
  APPROVED: "bg-emerald-50 text-emerald-800 border-emerald-200",
  CONFIRMED: "bg-emerald-50 text-emerald-800 border-emerald-200",
  COMPLETED: "bg-teal-50 text-teal-800 border-teal-200",
  SUCCESS: "bg-emerald-50 text-emerald-800 border-emerald-200",
  PAID: "bg-emerald-50 text-emerald-800 border-emerald-200",
  ACTIVE: "bg-emerald-50 text-emerald-800 border-emerald-200",
  RESOLVED: "bg-teal-50 text-teal-800 border-teal-200",
  PENDING: "bg-amber-50 text-amber-800 border-amber-200",
  REGISTERED: "bg-amber-50 text-amber-800 border-amber-200",
  SCHEDULED: "bg-amber-50 text-amber-800 border-amber-200",
  ISSUED: "bg-amber-50 text-amber-800 border-amber-200",
  HIGH: "bg-orange-50 text-orange-800 border-orange-200",
  URGENT: "bg-red-50 text-red-800 border-red-200",
  REJECTED: "bg-red-50 text-red-800 border-red-200",
  CANCELLED: "bg-stone-100 text-stone-700 border-stone-200",
  FAILED: "bg-red-50 text-red-800 border-red-200",
  REFUNDED: "bg-purple-50 text-purple-800 border-purple-200",
};

export default function StatusBadge({ status }) {
  const style = VARIANT_STYLES[status] || "bg-legal-sand text-legal-ink border-legal-border";
  return (
    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold border ${style}`}>
      {String(status || "").replaceAll("_", " ")}
    </span>
  );
}
