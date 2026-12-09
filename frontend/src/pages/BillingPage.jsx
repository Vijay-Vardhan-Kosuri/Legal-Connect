import React, { useEffect, useState } from "react";
import { Download } from "lucide-react";
import { billingApi } from "../services/endpoints";
import StatusBadge from "../components/StatusBadge";

export default function BillingPage() {
  const [payments, setPayments] = useState([]);
  const [invoices, setInvoices] = useState([]);

  useEffect(() => {
    billingApi.payments().then((r) => setPayments(r.data.results || r.data || [])).catch(() => {});
    billingApi.invoices().then((r) => setInvoices(r.data.results || r.data || [])).catch(() => {});
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-serif font-bold text-legal-green">Payments &amp; Invoices</h1>
        <p className="text-sm text-legal-muted">Razorpay test-mode transactions and downloadable PDF invoices.</p>
      </div>

      <div className="legal-card p-6">
        <h2 className="font-serif font-bold text-lg text-legal-green mb-4">Invoices</h2>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-legal-sand text-xs uppercase text-legal-muted">
              <tr>
                <th className="px-4 py-3">Invoice #</th>
                <th className="px-4 py-3">Title</th>
                <th className="px-4 py-3">Client</th>
                <th className="px-4 py-3">Total</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3 text-right">PDF</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-legal-border">
              {invoices.map((inv) => (
                <tr key={inv.id}>
                  <td className="px-4 py-3 font-mono text-xs font-semibold">{inv.invoice_number}</td>
                  <td className="px-4 py-3">{inv.title}</td>
                  <td className="px-4 py-3 text-xs">{inv.client_name}</td>
                  <td className="px-4 py-3 font-semibold">₹{inv.total_amount}</td>
                  <td className="px-4 py-3"><StatusBadge status={inv.status} /></td>
                  <td className="px-4 py-3 text-right">
                    <a href={billingApi.invoicePdfUrl(inv.id)} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 text-xs font-semibold text-legal-green hover:underline">
                      <Download className="w-3.5 h-3.5" /> PDF
                    </a>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="legal-card p-6">
        <h2 className="font-serif font-bold text-lg text-legal-green mb-4">Transaction History</h2>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-legal-sand text-xs uppercase text-legal-muted">
              <tr>
                <th className="px-4 py-3">Transaction Ref</th>
                <th className="px-4 py-3">Gateway Order</th>
                <th className="px-4 py-3">Amount</th>
                <th className="px-4 py-3">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-legal-border">
              {payments.map((p) => (
                <tr key={p.id}>
                  <td className="px-4 py-3 font-mono text-xs font-semibold">{p.transaction_ref}</td>
                  <td className="px-4 py-3 font-mono text-xs text-legal-muted">{p.gateway_order_id}</td>
                  <td className="px-4 py-3 font-semibold">₹{p.amount} {p.currency}</td>
                  <td className="px-4 py-3"><StatusBadge status={p.status} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
