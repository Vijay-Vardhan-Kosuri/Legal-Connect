import React, { useEffect, useState } from "react";
import { Link, NavLink, Outlet, useNavigate } from "react-router-dom";
import * as Icons from "lucide-react";
import { Bell, ChevronLeft, ChevronRight, LogOut, Menu, Scale, X } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { notificationsApi } from "../services/endpoints";
import { getNavForRole } from "../utils/rbac";

export default function DashboardLayout() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [collapsed, setCollapsed] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [notifications, setNotifications] = useState([]);
  const [notifOpen, setNotifOpen] = useState(false);

  const navItems = getNavForRole(user?.role_name);

  useEffect(() => {
    notificationsApi
      .list()
      .then((res) => setNotifications(res.data.results || res.data || []))
      .catch(() => {});
  }, []);

  const unreadCount = notifications.filter((n) => !n.is_read).length;

  const handleLogout = async () => {
    await logout();
    navigate("/login");
  };

  const handleMarkAllRead = async () => {
    await notificationsApi.markAllRead();
    setNotifications((prev) => prev.map((n) => ({ ...n, is_read: true })));
  };

  return (
    <div className="min-h-screen flex bg-legal-cream">
      {/* Desktop Sidebar */}
      <aside
        className={`hidden lg:flex flex-col bg-legal-green text-white transition-all duration-200 ${
          collapsed ? "w-20" : "w-64"
        } shrink-0 sticky top-0 h-screen`}
      >
        <div className="h-16 px-4 flex items-center justify-between border-b border-white/10">
          <Link to="/" className="flex items-center gap-2.5 overflow-hidden">
            <div className="w-9 h-9 rounded-lg bg-legal-gold flex items-center justify-center shrink-0">
              <Scale className="w-5 h-5 text-legal-green" />
            </div>
            {!collapsed && <span className="font-serif font-bold text-lg tracking-tight">LegalConnect</span>}
          </Link>
          <button
            onClick={() => setCollapsed(!collapsed)}
            className="p-1.5 rounded-lg hover:bg-white/10 text-white/80"
            aria-label="Toggle sidebar"
          >
            {collapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
          </button>
        </div>

        <nav className="flex-1 overflow-y-auto py-4 px-3 space-y-1">
          {navItems.map((item) => {
            const Icon = Icons[item.icon] || Icons.Circle;
            return (
              <NavLink
                key={item.path}
                to={item.path}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors ${
                    isActive ? "bg-legal-gold text-legal-green font-semibold" : "text-white/80 hover:bg-white/10 hover:text-white"
                  }`
                }
              >
                <Icon className="w-4 h-4 shrink-0" />
                {!collapsed && <span className="truncate">{item.label}</span>}
              </NavLink>
            );
          })}
        </nav>

        <div className="p-3 border-t border-white/10">
          <button
            onClick={handleLogout}
            className="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium text-white/80 hover:bg-white/10 hover:text-white"
          >
            <LogOut className="w-4 h-4 shrink-0" />
            {!collapsed && <span>Sign Out</span>}
          </button>
        </div>
      </aside>

      {/* Mobile Drawer */}
      {mobileOpen && (
        <div className="fixed inset-0 z-50 lg:hidden flex">
          <div className="fixed inset-0 bg-black/40" onClick={() => setMobileOpen(false)} />
          <aside className="relative w-64 bg-legal-green text-white flex flex-col h-full z-10">
            <div className="h-16 px-4 flex items-center justify-between border-b border-white/10">
              <span className="font-serif font-bold text-lg">LegalConnect</span>
              <button onClick={() => setMobileOpen(false)}>
                <X className="w-5 h-5" />
              </button>
            </div>
            <nav className="flex-1 overflow-y-auto py-4 px-3 space-y-1">
              {navItems.map((item) => {
                const Icon = Icons[item.icon] || Icons.Circle;
                return (
                  <NavLink
                    key={item.path}
                    to={item.path}
                    onClick={() => setMobileOpen(false)}
                    className={({ isActive }) =>
                      `flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium ${
                        isActive ? "bg-legal-gold text-legal-green font-semibold" : "text-white/80 hover:bg-white/10"
                      }`
                    }
                  >
                    <Icon className="w-4 h-4" />
                    <span>{item.label}</span>
                  </NavLink>
                );
              })}
            </nav>
          </aside>
        </div>
      )}

      {/* Main Content */}
      <div className="flex-1 flex flex-col min-w-0">
        <header className="h-16 bg-white border-b border-legal-border px-4 lg:px-8 flex items-center justify-between sticky top-0 z-30">
          <div className="flex items-center gap-3">
            <button onClick={() => setMobileOpen(true)} className="lg:hidden p-2 rounded-lg hover:bg-legal-sand">
              <Menu className="w-5 h-5 text-legal-ink" />
            </button>
            <div>
              <span className="text-xs font-semibold uppercase tracking-wider text-legal-goldDark">
                {user?.role_display || user?.role_name}
              </span>
              <h1 className="text-sm font-semibold text-legal-ink">Welcome, {user?.full_name}</h1>
            </div>
          </div>

          <div className="flex items-center gap-3 relative">
            <button
              onClick={() => setNotifOpen(!notifOpen)}
              className="relative p-2 rounded-lg hover:bg-legal-sand text-legal-ink"
              aria-label="Notifications"
            >
              <Bell className="w-5 h-5" />
              {unreadCount > 0 && (
                <span className="absolute top-1 right-1 w-4 h-4 rounded-full bg-legal-gold text-legal-green text-[10px] font-bold flex items-center justify-center">
                  {unreadCount}
                </span>
              )}
            </button>

            {notifOpen && (
              <div className="absolute right-0 top-12 w-80 legal-card p-4 z-40 shadow-xl">
                <div className="flex items-center justify-between mb-3">
                  <span className="text-sm font-semibold">Notifications</span>
                  <button onClick={handleMarkAllRead} className="text-xs text-legal-green hover:underline">
                    Mark all read
                  </button>
                </div>
                <div className="space-y-2 max-h-64 overflow-y-auto">
                  {notifications.length === 0 ? (
                    <p className="text-xs text-legal-muted py-4 text-center">No notifications yet.</p>
                  ) : (
                    notifications.slice(0, 6).map((n) => (
                      <div key={n.id} className={`p-2.5 rounded-lg text-xs border ${n.is_read ? "bg-white border-legal-border" : "bg-legal-sand border-legal-gold/40"}`}>
                        <p className="font-semibold text-legal-ink">{n.title}</p>
                        <p className="text-legal-muted mt-0.5">{n.message}</p>
                      </div>
                    ))
                  )}
                </div>
              </div>
            )}

            <Link
              to="/settings"
              className="flex items-center gap-2 pl-3 border-l border-legal-border hover:opacity-80"
            >
              <div className="w-8 h-8 rounded-full bg-legal-green text-legal-gold flex items-center justify-center text-xs font-bold">
                {(user?.first_name?.[0] || "U").toUpperCase()}
              </div>
            </Link>
          </div>
        </header>

        <main className="flex-1 p-4 lg:p-8 max-w-7xl w-full mx-auto">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
