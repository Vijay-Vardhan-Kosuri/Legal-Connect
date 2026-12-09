import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import AppointmentsPage from "../../pages/AppointmentsPage";

test("renders AppointmentsFilter", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <AppointmentsPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/All Statuses/i).length).toBeGreaterThan(0);
});
