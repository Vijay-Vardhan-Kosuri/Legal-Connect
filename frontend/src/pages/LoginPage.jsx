import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { Scale } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";

const loginSchema = z.object({
  email: z.string().email("Enter a valid email address"),
  password: z.string().min(6, "Password must be at least 6 characters"),
});

const DEMO_ACCOUNTS = [
  { label: "Super Admin", email: "superadmin@legalconnect.in" },
  { label: "Admin", email: "admin@legalconnect.in" },
  { label: "Lawyer", email: "lawyer1@legalconnect.in" },
  { label: "Client", email: "client1@legalconnect.in" },
  { label: "Paralegal", email: "paralegal@legalconnect.in" },
  { label: "Receptionist", email: "reception@legalconnect.in" },
  { label: "Finance Mgr", email: "finance@legalconnect.in" },
];

export default function LoginPage() {
  const { login } = useAuth();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const [errorMsg, setErrorMsg] = useState("");

  const {
    register,
    handleSubmit,
    setValue,
    formState: { errors, isSubmitting },
  } = useForm({
    resolver: zodResolver(loginSchema),
  });

  const onSubmit = async (values) => {
    setErrorMsg("");
    try {
      await login(values.email, values.password);
      addToast("Signed in to LegalConnect");
      navigate("/dashboard");
    } catch (err) {
      setErrorMsg(err.response?.data?.detail?.non_field_errors?.[0] || err.response?.data?.detail || "Invalid credentials");
    }
  };

  const fillDemo = (email) => {
    setValue("email", email);
    setValue("password", "LegalConnect@2026");
  };

  return (
    <div className="min-h-screen bg-legal-cream flex items-center justify-center p-4">
      <div className="w-full max-w-md space-y-6">
        <div className="text-center">
          <Link to="/" className="inline-flex items-center gap-2 text-legal-green">
            <div className="w-10 h-10 rounded-xl bg-legal-green flex items-center justify-center">
              <Scale className="w-5 h-5 text-legal-gold" />
            </div>
            <span className="font-serif font-bold text-2xl">LegalConnect</span>
          </Link>
          <p className="mt-2 text-sm text-legal-muted">Sign in to your enterprise legal workspace</p>
        </div>

        <div className="legal-card p-6 space-y-5">
          {errorMsg && (
            <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-red-800">{String(errorMsg)}</div>
          )}

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
            <div>
              <label className="block text-xs font-semibold text-legal-ink mb-1">Email Address</label>
              <input type="email" {...register("email")} className="input-field" placeholder="you@legalconnect.in" />
              {errors.email && <p className="mt-1 text-xs text-red-600">{errors.email.message}</p>}
            </div>

            <div>
              <label className="block text-xs font-semibold text-legal-ink mb-1">Password</label>
              <input type="password" {...register("password")} className="input-field" placeholder="••••••••" />
              {errors.password && <p className="mt-1 text-xs text-red-600">{errors.password.message}</p>}
            </div>

            <button type="submit" disabled={isSubmitting} className="btn-primary w-full">
              {isSubmitting ? "Signing in..." : "Sign In"}
            </button>
          </form>

          <div className="pt-4 border-t border-legal-border">
            <p className="text-xs font-semibold text-legal-muted mb-2">Quick Demo Role Login (Password: LegalConnect@2026)</p>
            <div className="flex flex-wrap gap-1.5">
              {DEMO_ACCOUNTS.map((acc) => (
                <button
                  key={acc.email}
                  type="button"
                  onClick={() => fillDemo(acc.email)}
                  className="px-2.5 py-1 rounded-md bg-legal-sand hover:bg-legal-border text-xs font-medium text-legal-green"
                >
                  {acc.label}
                </button>
              ))}
            </div>
          </div>

          <p className="text-center text-xs text-legal-muted">
            New to LegalConnect?{" "}
            <Link to="/register" className="text-legal-green font-semibold hover:underline">
              Create an account
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
