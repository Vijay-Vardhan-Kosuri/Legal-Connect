import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import DocumentsPage from "../../pages/DocumentsPage";

test("renders DocumentsForm", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <DocumentsPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Upload/i).length).toBeGreaterThan(0);
});
