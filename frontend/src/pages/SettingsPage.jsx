import React, { useState } from "react";
import { useAuth } from "../context/AuthContext";
import { useToast } from "../context/ToastContext";
import { authApi } from "../services/endpoints";

export default function SettingsPage() {
  const { user, refreshUser } = useAuth();
  const { addToast } = useToast();
  const [profile, setProfile] = useState({
    first_name: user?.first_name || "",
    last_name: user?.last_name || "",
    phone: user?.phone || "",
    city: user?.profile?.city || "",
    bio: user?.profile?.bio || "",
  });

  const handleSave = async (e) => {
    e.preventDefault();
    try {
      await authApi.updateMe(profile);
      await refreshUser();
      addToast("Profile updated");
    } catch {
      addToast("Could not update profile", "error");
    }
  };

  return (
    <div className="max-w-2xl space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Profile Settings</h1>
        <p className="text-sm text-legal-muted">Update your personal contact details and preferences.</p>
      </div>

      <form onSubmit={handleSave} className="legal-card p-6 space-y-4">
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-semibold mb-1">First Name</label>
            <input value={profile.first_name} onChange={(e) => setProfile({ ...profile, first_name: e.target.value })} className="input-field" />
          </div>
          <div>
            <label className="block text-xs font-semibold mb-1">Last Name</label>
            <input value={profile.last_name} onChange={(e) => setProfile({ ...profile, last_name: e.target.value })} className="input-field" />
          </div>
        </div>
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-semibold mb-1">Phone</label>
            <input value={profile.phone} onChange={(e) => setProfile({ ...profile, phone: e.target.value })} className="input-field" />
          </div>
          <div>
            <label className="block text-xs font-semibold mb-1">City</label>
            <input value={profile.city} onChange={(e) => setProfile({ ...profile, city: e.target.value })} className="input-field" />
          </div>
        </div>
        <div>
          <label className="block text-xs font-semibold mb-1">Bio</label>
          <textarea rows={3} value={profile.bio} onChange={(e) => setProfile({ ...profile, bio: e.target.value })} className="input-field" />
        </div>
        <button type="submit" className="btn-primary">Save Changes</button>
      </form>
    </div>
  );
}
