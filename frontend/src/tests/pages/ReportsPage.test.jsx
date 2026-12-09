import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import ReportsPage from "../../pages/ReportsPage";

test("renders ReportsPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <ReportsPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Analytics/i).length).toBeGreaterThan(0);
});
