import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import LandingPage from "../../pages/LandingPage";

test("renders LandingPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <LandingPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Trusted Counsel/i).length).toBeGreaterThan(0);
});
