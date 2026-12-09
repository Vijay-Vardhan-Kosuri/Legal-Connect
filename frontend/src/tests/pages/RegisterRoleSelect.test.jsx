import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import RegisterPage from "../../pages/RegisterPage";

test("renders RegisterRoleSelect", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <RegisterPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Account Type/i).length).toBeGreaterThan(0);
});
