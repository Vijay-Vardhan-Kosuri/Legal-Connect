import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import SettingsPage from "../../pages/SettingsPage";

test("renders SettingsPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <SettingsPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Profile Settings/i).length).toBeGreaterThan(0);
});
