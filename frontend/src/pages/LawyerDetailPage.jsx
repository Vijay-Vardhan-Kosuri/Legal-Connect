import React, { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { Calendar, CheckCircle2, MapPin, Star } from "lucide-react";
import { appointmentsApi, lawyersApi, reviewsApi } from "../services/endpoints";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";

export default function LawyerDetailPage() {
  const { id } = useParams();
  const { user } = useAuth();
  const { addToast } = useToast();
  const navigate = useNavigate();

  const [lawyer, setLawyer] = useState(null);
  const [reviews, setReviews] = useState([]);
  const [booking, setBooking] = useState({
    scheduled_date: new Date(Date.now() + 86400000).toISOString().split("T")[0],
    start_time: "10:00",
    end_time: "10:30",
    consultation_type: "ONLINE",
    reason: "",
  });
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    lawyersApi.get(id).then((res) => setLawyer(res.data));
    reviewsApi.list({ lawyer: id }).then((res) => setReviews(res.data.results || res.data || [])).catch(() => {});
  }, [id]);

  const handleBook = async (e) => {
    e.preventDefault();
    if (!user) {
      navigate("/login");
      return;
    }
    setSubmitting(true);
    try {
      await appointmentsApi.create({ ...booking, lawyer: Number(id) });
      addToast("Appointment booked successfully!");
      navigate("/appointments");
    } catch (err) {
      addToast(err.response?.data?.detail?.[0] || err.response?.data?.detail || "Booking failed", "error");
    } finally {
      setSubmitting(false);
    }
  };

  if (!lawyer) return <div className="p-8 text-sm text-legal-muted">Loading advocate profile...</div>;

  return (
    <div className="grid lg:grid-cols-3 gap-6">
      <div className="lg:col-span-2 space-y-6">
        <div className="legal-card p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <span className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 bg-emerald-50 px-2.5 py-0.5 rounded-full">
                <CheckCircle2 className="w-3.5 h-3.5" /> Bar Verified ({lawyer.bar_registration_number})
              </span>
              <h1 className="mt-2 text-2xl font-serif font-bold text-legal-green">Adv. {lawyer.full_name}</h1>
              <p className="text-sm text-legal-muted">{lawyer.headline}</p>
            </div>
            <div className="text-right">
              <div className="inline-flex items-center gap-1 text-legal-goldDark font-bold">
                <Star className="w-4 h-4 fill-current" /> {lawyer.average_rating} ({lawyer.total_reviews} reviews)
              </div>
              <p className="text-xs text-legal-muted mt-1 flex items-center justify-end gap-1">
                <MapPin className="w-3.5 h-3.5" /> {lawyer.city}
              </p>
            </div>
          </div>

          <p className="mt-4 text-sm text-legal-ink leading-relaxed">{lawyer.bio}</p>

          <div className="mt-5 grid sm:grid-cols-3 gap-4 pt-4 border-t border-legal-border text-xs">
            <div>
              <span className="text-legal-muted">Experience</span>
              <p className="font-semibold text-legal-ink mt-0.5">{lawyer.years_of_experience} Years</p>
            </div>
            <div>
              <span className="text-legal-muted">Courts</span>
              <p className="font-semibold text-legal-ink mt-0.5">{lawyer.courts_practicing}</p>
            </div>
            <div>
              <span className="text-legal-muted">Consultation Fee</span>
              <p className="font-semibold text-legal-green mt-0.5">₹{lawyer.consultation_fee}</p>
            </div>
          </div>
        </div>

        <div className="legal-card p-6">
          <h2 className="font-serif font-bold text-lg text-legal-green mb-4">Client Reviews</h2>
          {reviews.length === 0 ? (
            <p className="text-sm text-legal-muted">No reviews yet.</p>
          ) : (
            <div className="space-y-3">
              {reviews.map((rev) => (
                <div key={rev.id} className="p-4 rounded-lg bg-legal-cream border border-legal-border">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-semibold">{rev.title || "Verified Consultation"}</span>
                    <span className="text-xs font-bold text-legal-goldDark">★ {rev.rating}/5</span>
                  </div>
                  <p className="mt-1 text-xs text-legal-muted">{rev.comment}</p>
                  <p className="mt-2 text-[11px] text-legal-muted">— {rev.client_name}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      <div className="legal-card p-6 h-fit sticky top-24">
        <h2 className="font-serif font-bold text-lg text-legal-green flex items-center gap-2 mb-4">
          <Calendar className="w-5 h-5 text-legal-gold" /> Book Consultation
        </h2>
        <form onSubmit={handleBook} className="space-y-4">
          <div>
            <label className="block text-xs font-semibold mb-1">Date</label>
            <input
              type="date"
              value={booking.scheduled_date}
              onChange={(e) => setBooking({ ...booking, scheduled_date: e.target.value })}
              className="input-field"
              required
            />
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-semibold mb-1">Start Time</label>
              <input
                type="time"
                value={booking.start_time}
                onChange={(e) => setBooking({ ...booking, start_time: e.target.value })}
                className="input-field"
                required
              />
            </div>
            <div>
              <label className="block text-xs font-semibold mb-1">End Time</label>
              <input
                type="time"
                value={booking.end_time}
                onChange={(e) => setBooking({ ...booking, end_time: e.target.value })}
                className="input-field"
                required
              />
            </div>
          </div>
          <div>
            <label className="block text-xs font-semibold mb-1">Consultation Mode</label>
            <select
              value={booking.consultation_type}
              onChange={(e) => setBooking({ ...booking, consultation_type: e.target.value })}
              className="input-field"
            >
              <option value="ONLINE">Online Video Consultation</option>
              <option value="IN_PERSON">In-Person Office Visit</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-semibold mb-1">Matter / Reason</label>
            <textarea
              rows={3}
              value={booking.reason}
              onChange={(e) => setBooking({ ...booking, reason: e.target.value })}
              className="input-field"
              placeholder="Briefly describe your legal consultation topic..."
              required
            />
          </div>
          <button type="submit" disabled={submitting} className="btn-primary w-full">
            {submitting ? "Booking..." : `Confirm Booking (₹${lawyer.consultation_fee})`}
          </button>
        </form>
      </div>
    </div>
  );
}
