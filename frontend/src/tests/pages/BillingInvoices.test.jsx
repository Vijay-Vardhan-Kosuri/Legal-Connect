import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import BillingPage from "../../pages/BillingPage";

test("renders BillingInvoices", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <BillingPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Invoices/i).length).toBeGreaterThan(0);
});
