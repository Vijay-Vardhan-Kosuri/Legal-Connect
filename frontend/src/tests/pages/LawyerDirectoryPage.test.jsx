import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import LawyerDirectoryPage from "../../pages/LawyerDirectoryPage";

test("renders LawyerDirectoryPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <LawyerDirectoryPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Verified Lawyer Directory/i).length).toBeGreaterThan(0);
});
