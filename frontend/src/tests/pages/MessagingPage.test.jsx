import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import MessagingPage from "../../pages/MessagingPage";

test("renders MessagingPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <MessagingPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Secure Messaging/i).length).toBeGreaterThan(0);
});
