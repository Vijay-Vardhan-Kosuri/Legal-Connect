export const ROLES = {
  SUPER_ADMIN: "SUPER_ADMIN",
  ADMIN: "ADMIN",
  LAWYER: "LAWYER",
  CLIENT: "CLIENT",
  LEGAL_ASSISTANT: "LEGAL_ASSISTANT",
  RECEPTIONIST: "RECEPTIONIST",
  FINANCE_MANAGER: "FINANCE_MANAGER",
};

export const ROLE_NAV_ITEMS = [
  { label: "Dashboard", path: "/dashboard", icon: "LayoutDashboard", roles: Object.values(ROLES) },
  { label: "Lawyer Directory", path: "/lawyers", icon: "Scale", roles: [ROLES.CLIENT, ROLES.ADMIN, ROLES.SUPER_ADMIN, ROLES.RECEPTIONIST] },
  { label: "Appointments", path: "/appointments", icon: "CalendarCheck", roles: [ROLES.CLIENT, ROLES.LAWYER, ROLES.LEGAL_ASSISTANT, ROLES.RECEPTIONIST, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Availability", path: "/availability", icon: "Clock", roles: [ROLES.LAWYER, ROLES.RECEPTIONIST, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Legal Cases", path: "/cases", icon: "Briefcase", roles: [ROLES.CLIENT, ROLES.LAWYER, ROLES.LEGAL_ASSISTANT, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Documents", path: "/documents", icon: "FileText", roles: [ROLES.CLIENT, ROLES.LAWYER, ROLES.LEGAL_ASSISTANT, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Hearings & Calendar", path: "/calendar", icon: "Gavel", roles: [ROLES.CLIENT, ROLES.LAWYER, ROLES.LEGAL_ASSISTANT, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Messaging", path: "/messaging", icon: "MessageSquare", roles: [ROLES.CLIENT, ROLES.LAWYER, ROLES.LEGAL_ASSISTANT, ROLES.RECEPTIONIST, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Payments & Invoices", path: "/billing", icon: "CreditCard", roles: [ROLES.CLIENT, ROLES.LAWYER, ROLES.FINANCE_MANAGER, ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "Reports & Analytics", path: "/reports", icon: "BarChart3", roles: [ROLES.FINANCE_MANAGER, ROLES.ADMIN, ROLES.SUPER_ADMIN, ROLES.LAWYER] },
  { label: "Lawyer Verifications", path: "/admin/verifications", icon: "ShieldCheck", roles: [ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "User Management", path: "/admin/users", icon: "Users", roles: [ROLES.ADMIN, ROLES.SUPER_ADMIN] },
  { label: "RBAC & Audit Logs", path: "/admin/rbac", icon: "Lock", roles: [ROLES.SUPER_ADMIN, ROLES.ADMIN] },
  { label: "Profile Settings", path: "/settings", icon: "Settings", roles: Object.values(ROLES) },
];

export function getNavForRole(roleName) {
  if (!roleName) return [];
  if (roleName === ROLES.SUPER_ADMIN) return ROLE_NAV_ITEMS;
  return ROLE_NAV_ITEMS.filter((item) => item.roles.includes(roleName));
}
