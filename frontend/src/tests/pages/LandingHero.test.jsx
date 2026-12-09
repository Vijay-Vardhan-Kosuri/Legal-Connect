import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import LandingPage from "../../pages/LandingPage";

test("renders LandingHero", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <LandingPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Enterprise Legal Operations/i).length).toBeGreaterThan(0);
});
