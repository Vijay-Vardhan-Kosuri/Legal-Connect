import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { Scale } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";

const registerSchema = z.object({
  first_name: z.string().min(2, "First name is required"),
  last_name: z.string().min(2, "Last name is required"),
  email: z.string().email("Valid email required"),
  phone: z.string().optional(),
  role: z.enum(["CLIENT", "LAWYER"]),
  city: z.string().optional(),
  bar_registration_number: z.string().optional(),
  password: z.string().min(8, "Minimum 8 characters"),
});

export default function RegisterPage() {
  const { register: registerUser } = useAuth();
  const { addToast } = useToast();
  const navigate = useNavigate();
  const [errorMsg, setErrorMsg] = useState("");

  const {
    register,
    handleSubmit,
    watch,
    formState: { errors, isSubmitting },
  } = useForm({
    resolver: zodResolver(registerSchema),
    defaultValues: { role: "CLIENT" },
  });

  const selectedRole = watch("role");

  const onSubmit = async (values) => {
    setErrorMsg("");
    try {
      await registerUser(values);
      addToast("Account created successfully");
      navigate("/dashboard");
    } catch (err) {
      setErrorMsg(JSON.stringify(err.response?.data?.detail || "Registration failed"));
    }
  };

  return (
    <div className="min-h-screen bg-legal-cream flex items-center justify-center p-4">
      <div className="w-full max-w-lg space-y-6">
        <div className="text-center">
          <Link to="/" className="inline-flex items-center gap-2 text-legal-green">
            <div className="w-10 h-10 rounded-xl bg-legal-green flex items-center justify-center">
              <Scale className="w-5 h-5 text-legal-gold" />
            </div>
            <span className="font-serif font-bold text-2xl">LegalConnect</span>
          </Link>
          <p className="mt-2 text-sm text-legal-muted">Create your Client or Advocate account</p>
        </div>

        <div className="legal-card p-6 space-y-4">
          {errorMsg && <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-red-800">{errorMsg}</div>}

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="block text-xs font-semibold mb-1">First Name</label>
                <input {...register("first_name")} className="input-field" placeholder="Rohan" />
                {errors.first_name && <p className="mt-1 text-xs text-red-600">{errors.first_name.message}</p>}
              </div>
              <div>
                <label className="block text-xs font-semibold mb-1">Last Name</label>
                <input {...register("last_name")} className="input-field" placeholder="Kapoor" />
                {errors.last_name && <p className="mt-1 text-xs text-red-600">{errors.last_name.message}</p>}
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold mb-1">Account Type</label>
              <select {...register("role")} className="input-field">
                <option value="CLIENT">Client (Seeking Legal Counsel)</option>
                <option value="LAWYER">Lawyer / Advocate</option>
              </select>
            </div>

            {selectedRole === "LAWYER" && (
              <div>
                <label className="block text-xs font-semibold mb-1">Bar Registration Number</label>
                <input {...register("bar_registration_number")} className="input-field" placeholder="D/1234/2020" />
              </div>
            )}

            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="block text-xs font-semibold mb-1">Email</label>
                <input type="email" {...register("email")} className="input-field" placeholder="rohan@example.com" />
                {errors.email && <p className="mt-1 text-xs text-red-600">{errors.email.message}</p>}
              </div>
              <div>
                <label className="block text-xs font-semibold mb-1">City</label>
                <input {...register("city")} className="input-field" placeholder="New Delhi" />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold mb-1">Password</label>
              <input type="password" {...register("password")} className="input-field" placeholder="Min. 8 characters" />
              {errors.password && <p className="mt-1 text-xs text-red-600">{errors.password.message}</p>}
            </div>

            <button type="submit" disabled={isSubmitting} className="btn-primary w-full">
              {isSubmitting ? "Creating account..." : "Create Account"}
            </button>
          </form>

          <p className="text-center text-xs text-legal-muted">
            Already registered?{" "}
            <Link to="/login" className="text-legal-green font-semibold hover:underline">
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
