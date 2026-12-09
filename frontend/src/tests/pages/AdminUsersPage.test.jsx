import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import AdminUsersPage from "../../pages/AdminUsersPage";

test("renders AdminUsersPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <AdminUsersPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/User Management/i).length).toBeGreaterThan(0);
});
