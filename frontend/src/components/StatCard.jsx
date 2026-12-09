import React from "react";

export default function StatCard({ title, value, subtitle, icon: Icon, accent = "green" }) {
  const accentBg = accent === "gold" ? "bg-legal-gold/15 text-legal-goldDark" : "bg-legal-green/10 text-legal-green";
  return (
    <div className="legal-card p-5 flex items-start justify-between gap-4">
      <div>
        <p className="text-xs font-semibold uppercase tracking-wider text-legal-muted">{title}</p>
        <p className="mt-2 text-2xl font-bold text-legal-ink">{value}</p>
        {subtitle && <p className="mt-1 text-xs text-legal-muted">{subtitle}</p>}
      </div>
      {Icon && (
        <div className={`p-3 rounded-xl ${accentBg}`}>
          <Icon className="w-5 h-5" />
        </div>
      )}
    </div>
  );
}
