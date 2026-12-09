import React, { createContext, useContext, useEffect, useState } from "react";
import { authApi } from "../services/endpoints";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  const loadUser = async () => {
    const token = localStorage.getItem("lc_access_token");
    if (!token) {
      setLoading(false);
      return;
    }
    try {
      const res = await authApi.me();
      setUser(res.data);
    } catch {
      localStorage.removeItem("lc_access_token");
      localStorage.removeItem("lc_refresh_token");
      setUser(null);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadUser();
  }, []);

  const login = async (email, password) => {
    const res = await authApi.login({ email, password });
    localStorage.setItem("lc_access_token", res.data.access);
    localStorage.setItem("lc_refresh_token", res.data.refresh);
    setUser(res.data.user);
    return res.data.user;
  };

  const register = async (payload) => {
    const res = await authApi.register(payload);
    localStorage.setItem("lc_access_token", res.data.access);
    localStorage.setItem("lc_refresh_token", res.data.refresh);
    setUser(res.data.user);
    return res.data.user;
  };

  const logout = async () => {
    const refresh = localStorage.getItem("lc_refresh_token");
    try {
      await authApi.logout(refresh);
    } catch {
      // ignore network error on logout
    }
    localStorage.removeItem("lc_access_token");
    localStorage.removeItem("lc_refresh_token");
    setUser(null);
  };

  const hasRole = (...roles) => {
    if (!user) return false;
    if (user.role_name === "SUPER_ADMIN") return true;
    return roles.includes(user.role_name);
  };

  const hasPermission = (codename) => {
    if (!user) return false;
    if (user.permissions?.includes("*")) return true;
    return user.permissions?.includes(codename) || false;
  };

  return (
    <AuthContext.Provider
      value={{ user, loading, login, register, logout, refreshUser: loadUser, hasRole, hasPermission }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");
  return ctx;
}
