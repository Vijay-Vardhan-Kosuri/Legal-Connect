import React from "react";
import { Link } from "react-router-dom";
import { ArrowRight, CalendarCheck, FileLock2, Gavel, Scale, ShieldCheck } from "lucide-react";

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-legal-cream text-legal-ink">
      {/* Header */}
      <header className="border-b border-legal-border bg-white/80 backdrop-blur sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <Link to="/" className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-lg bg-legal-green flex items-center justify-center">
              <Scale className="w-5 h-5 text-legal-gold" />
            </div>
            <span className="font-serif font-bold text-xl text-legal-green">LegalConnect</span>
          </Link>
          <nav className="hidden md:flex items-center gap-6 text-sm font-medium text-legal-muted">
            <Link to="/lawyers" className="hover:text-legal-green">Find a Lawyer</Link>
            <a href="#features" className="hover:text-legal-green">Platform</a>
            <a href="#roles" className="hover:text-legal-green">Enterprise RBAC</a>
          </nav>
          <div className="flex items-center gap-3">
            <Link to="/login" className="btn-outline">Sign In</Link>
            <Link to="/register" className="btn-primary">Get Started</Link>
          </div>
        </div>
      </header>

      {/* Hero */}
      <section className="bg-legal-green text-white py-20 lg:py-28">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid lg:grid-cols-2 gap-12 items-center">
          <div>
            <span className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/10 text-legal-gold text-xs font-semibold tracking-wide uppercase">
              <ShieldCheck className="w-4 h-4" /> Enterprise Legal Operations Platform
            </span>
            <h1 className="mt-6 text-4xl lg:text-5xl font-serif font-bold leading-tight">
              Trusted Counsel, Seamless Appointments &amp; Confidential Case Management.
            </h1>
            <p className="mt-5 text-base text-white/80 leading-relaxed max-w-xl">
              LegalConnect unifies verified advocate discovery, conflict-free consultation scheduling,
              encrypted case workspaces, court hearing calendars, and Razorpay-backed legal billing
              under a strict 7-role RBAC architecture.
            </p>
            <div className="mt-8 flex flex-wrap gap-4">
              <Link to="/lawyers" className="btn-gold px-6 py-3 text-base">
                Browse Verified Lawyers <ArrowRight className="w-4 h-4" />
              </Link>
              <Link to="/login" className="inline-flex items-center gap-2 px-6 py-3 rounded-lg border border-white/25 text-white hover:bg-white/10 font-medium">
                Explore Demo Workspace
              </Link>
            </div>
          </div>

          <div className="grid sm:grid-cols-2 gap-4">
            {[
              { icon: CalendarCheck, title: "Smart Scheduling", desc: "Real-time slot availability with automated conflict prevention." },
              { icon: Gavel, title: "Case & Hearing Tracking", desc: "End-to-end litigation lifecycle, notes, and court dates." },
              { icon: FileLock2, title: "Document Vault", desc: "Versioned evidence uploads with strict access auditing." },
              { icon: ShieldCheck, title: "7-Role RBAC", desc: "Object-level isolation across clients, counsel, and staff." },
            ].map((card) => (
              <div key={card.title} className="p-5 rounded-xl bg-white/10 border border-white/15 backdrop-blur-sm">
                <card.icon className="w-6 h-6 text-legal-gold mb-3" />
                <h3 className="font-semibold text-base">{card.title}</h3>
                <p className="mt-1 text-xs text-white/75 leading-relaxed">{card.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features */}
      <section id="features" className="py-16 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center max-w-2xl mx-auto mb-12">
          <h2 className="text-3xl font-serif font-bold text-legal-green">Built for Modern Legal Practices</h2>
          <p className="mt-2 text-sm text-legal-muted">
            Every workflow is backed by database transactions, audit trails, and role-scoped analytics.
          </p>
        </div>
        <div id="roles" className="grid md:grid-cols-3 gap-6">
          {[
            { title: "For Clients", body: "Discover verified advocates by specialization, book online or in-person consultations, pay securely, and track every case milestone." },
            { title: "For Lawyers & Paralegals", body: "Manage availability, confirm appointments, organize versioned case documents, schedule hearings, and issue PDF invoices." },
            { title: "For Admins & Finance", body: "Verify bar credentials, oversee platform-wide analytics, process refunds, and inspect immutable security audit logs." },
          ].map((item) => (
            <div key={item.title} className="legal-card p-6">
              <h3 className="font-serif font-bold text-lg text-legal-green">{item.title}</h3>
              <p className="mt-2 text-sm text-legal-muted leading-relaxed">{item.body}</p>
            </div>
          ))}
        </div>
      </section>

      <footer className="border-t border-legal-border bg-white py-8 text-center text-xs text-legal-muted">
        &copy; {new Date().getFullYear()} LegalConnect Enterprise Platform. All rights reserved.
      </footer>
    </div>
  );
}
