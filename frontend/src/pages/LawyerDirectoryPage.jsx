import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { MapPin, Search, Star, Briefcase, Scale } from "lucide-react";
import { lawyersApi } from "../services/endpoints";
import EmptyState from "../components/EmptyState";

export default function LawyerDirectoryPage() {
  const [lawyers, setLawyers] = useState([]);
  const [specializations, setSpecializations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({ search: "", city: "", specialization: "", max_fee: "" });

  const fetchLawyers = async (params = filters) => {
    setLoading(true);
    try {
      const cleanParams = Object.fromEntries(Object.entries(params).filter(([, v]) => v !== ""));
      const res = await lawyersApi.list(cleanParams);
      setLawyers(res.data.results || res.data || []);
    } catch {
      setLawyers([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    lawyersApi.specializations().then((res) => setSpecializations(res.data || [])).catch(() => {});
    fetchLawyers();
  }, []);

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-serif font-bold text-legal-green">Verified Lawyer Directory</h1>
          <p className="text-sm text-legal-muted">Search Bar-verified advocates by practice area, city, and fee.</p>
        </div>
      </div>

      {/* Filters */}
      <div className="legal-card p-4 grid sm:grid-cols-2 lg:grid-cols-5 gap-3">
        <div className="relative lg:col-span-2">
          <Search className="w-4 h-4 text-legal-muted absolute left-3 top-3" />
          <input
            value={filters.search}
            onChange={(e) => setFilters({ ...filters, search: e.target.value })}
            placeholder="Search by name, headline, bar number..."
            className="input-field pl-9"
          />
        </div>
        <select
          value={filters.specialization}
          onChange={(e) => setFilters({ ...filters, specialization: e.target.value })}
          className="input-field"
        >
          <option value="">All Practice Areas</option>
          {specializations.map((s) => (
            <option key={s.id} value={s.slug}>{s.name}</option>
          ))}
        </select>
        <input
          value={filters.city}
          onChange={(e) => setFilters({ ...filters, city: e.target.value })}
          placeholder="City (e.g., New Delhi)"
          className="input-field"
        />
        <button onClick={() => fetchLawyers(filters)} className="btn-primary">
          Apply Filters
        </button>
      </div>

      {/* Results */}
      {loading ? (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
          {[1, 2, 3].map((i) => (
            <div key={i} className="legal-card p-6 h-56 animate-pulse bg-legal-sand/50" />
          ))}
        </div>
      ) : lawyers.length === 0 ? (
        <EmptyState icon={Scale} title="No matching lawyers found" description="Try adjusting your city or specialization filters." />
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
          {lawyers.map((lawyer) => (
            <div key={lawyer.id} className="legal-card p-6 flex flex-col justify-between">
              <div>
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <h3 className="font-serif font-bold text-lg text-legal-green">Adv. {lawyer.full_name}</h3>
                    <p className="text-xs text-legal-muted">{lawyer.headline}</p>
                  </div>
                  <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-legal-gold/15 text-legal-goldDark text-xs font-semibold">
                    <Star className="w-3.5 h-3.5 fill-current" /> {lawyer.average_rating || "New"}
                  </span>
                </div>

                <div className="mt-4 flex flex-wrap gap-1.5">
                  {lawyer.specializations?.map((s) => (
                    <span key={s.id} className="px-2 py-0.5 rounded-md bg-legal-sand text-legal-green text-xs font-medium">
                      {s.name}
                    </span>
                  ))}
                </div>

                <div className="mt-4 space-y-1.5 text-xs text-legal-muted">
                  <p className="flex items-center gap-1.5"><MapPin className="w-3.5 h-3.5" /> {lawyer.city}{lawyer.state ? `, ${lawyer.state}` : ""}</p>
                  <p className="flex items-center gap-1.5"><Briefcase className="w-3.5 h-3.5" /> {lawyer.years_of_experience} yrs experience</p>
                </div>
              </div>

              <div className="mt-5 pt-4 border-t border-legal-border flex items-center justify-between">
                <div>
                  <span className="text-xs text-legal-muted">Consultation</span>
                  <p className="text-base font-bold text-legal-ink">₹{lawyer.consultation_fee}</p>
                </div>
                <Link to={`/lawyers/${lawyer.id}`} className="btn-primary text-xs px-3.5 py-2">
                  View &amp; Book
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
