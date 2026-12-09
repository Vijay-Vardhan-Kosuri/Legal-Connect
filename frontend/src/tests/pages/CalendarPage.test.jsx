import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import CalendarPage from "../../pages/CalendarPage";

test("renders CalendarPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <CalendarPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Hearings/i).length).toBeGreaterThan(0);
});
