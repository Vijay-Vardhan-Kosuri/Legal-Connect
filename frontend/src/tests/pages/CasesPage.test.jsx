import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import CasesPage from "../../pages/CasesPage";

test("renders CasesPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <CasesPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Legal Case Management/i).length).toBeGreaterThan(0);
});
