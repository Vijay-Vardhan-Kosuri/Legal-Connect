import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import AdminRbacAuditPage from "../../pages/AdminRbacAuditPage";

test("renders AdminRbacAuditPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <AdminRbacAuditPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/RBAC Roles/i).length).toBeGreaterThan(0);
});
