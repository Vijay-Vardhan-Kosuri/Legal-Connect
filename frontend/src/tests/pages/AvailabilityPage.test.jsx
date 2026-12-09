import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import AvailabilityPage from "../../pages/AvailabilityPage";

test("renders AvailabilityPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <AvailabilityPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Availability Schedule/i).length).toBeGreaterThan(0);
});
