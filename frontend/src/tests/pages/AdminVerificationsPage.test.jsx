import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import AdminVerificationsPage from "../../pages/AdminVerificationsPage";

test("renders AdminVerificationsPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <AdminVerificationsPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Lawyer Credential Verification/i).length).toBeGreaterThan(0);
});
