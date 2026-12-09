import React, { useEffect, useState } from "react";
import { Send } from "lucide-react";
import { messagingApi } from "../services/endpoints";
import { useAuth } from "../context/AuthContext";

export default function MessagingPage() {
  const { user } = useAuth();
  const [conversations, setConversations] = useState([]);
  const [activeConv, setActiveConv] = useState(null);
  const [messages, setMessages] = useState([]);
  const [body, setBody] = useState("");

  useEffect(() => {
    messagingApi.conversations().then((r) => {
      const list = r.data.results || r.data || [];
      setConversations(list);
      if (list[0]) setActiveConv(list[0]);
    }).catch(() => {});
  }, []);

  useEffect(() => {
    if (!activeConv) return;
    messagingApi.messages(activeConv.id).then((r) => setMessages(r.data || [])).catch(() => {});
    messagingApi.markRead(activeConv.id).catch(() => {});
  }, [activeConv]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!body.trim() || !activeConv) return;
    const res = await messagingApi.sendMessage(activeConv.id, { body });
    setMessages((prev) => [...prev, res.data]);
    setBody("");
  };

  return (
    <div className="space-y-4">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Secure Messaging</h1>
        <p className="text-sm text-legal-muted">Privileged client-counsel communication threads.</p>
      </div>

      <div className="legal-card grid md:grid-cols-3 min-h-[480px] overflow-hidden">
        <div className="border-r border-legal-border p-4 space-y-2 bg-legal-cream/50">
          <h2 className="text-xs font-semibold uppercase text-legal-muted mb-3">Conversations</h2>
          {conversations.map((c) => (
            <button
              key={c.id}
              onClick={() => setActiveConv(c)}
              className={`w-full text-left p-3 rounded-lg border text-sm transition-colors ${
                activeConv?.id === c.id ? "bg-legal-green text-white border-legal-green" : "bg-white border-legal-border hover:bg-legal-sand"
              }`}
            >
              <p className="font-semibold truncate">{c.subject}</p>
              <p className={`text-xs truncate mt-0.5 ${activeConv?.id === c.id ? "text-white/75" : "text-legal-muted"}`}>
                {c.last_message?.body || "No messages yet"}
              </p>
            </button>
          ))}
        </div>

        <div className="md:col-span-2 flex flex-col justify-between p-4">
          <div className="space-y-3 overflow-y-auto max-h-[380px] pr-2">
            {messages.map((m) => {
              const mine = m.sender === user?.id;
              return (
                <div key={m.id} className={`flex flex-col ${mine ? "items-end" : "items-start"}`}>
                  <div className={`max-w-md px-4 py-2.5 rounded-xl text-sm ${mine ? "bg-legal-green text-white" : "bg-legal-sand text-legal-ink"}`}>
                    <p className="text-[11px] font-semibold opacity-75 mb-0.5">{m.sender_name}</p>
                    <p>{m.body}</p>
                  </div>
                </div>
              );
            })}
          </div>

          {activeConv && (
            <form onSubmit={handleSend} className="mt-4 pt-3 border-t border-legal-border flex gap-2">
              <input value={body} onChange={(e) => setBody(e.target.value)} placeholder="Type a confidential message..." className="input-field flex-1" />
              <button type="submit" className="btn-primary"><Send className="w-4 h-4" /> Send</button>
            </form>
          )}
        </div>
      </div>
    </div>
  );
}
