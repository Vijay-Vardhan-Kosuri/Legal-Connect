import React from "react";

export default function EmptyState({ icon: Icon, title, description, action }) {
  return (
    <div className="legal-card p-10 text-center flex flex-col items-center justify-center">
      {Icon && (
        <div className="w-12 h-12 rounded-full bg-legal-sand flex items-center justify-center text-legal-green mb-4">
          <Icon className="w-6 h-6" />
        </div>
      )}
      <h3 className="text-base font-semibold text-legal-ink">{title}</h3>
      {description && <p className="mt-1 text-sm text-legal-muted max-w-md">{description}</p>}
      {action && <div className="mt-5">{action}</div>}
    </div>
  );
}
