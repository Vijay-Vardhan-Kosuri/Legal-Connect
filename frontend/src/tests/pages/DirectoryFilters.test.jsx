import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import LawyerDirectoryPage from "../../pages/LawyerDirectoryPage";

test("renders DirectoryFilters", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <LawyerDirectoryPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Apply Filters/i).length).toBeGreaterThan(0);
});
