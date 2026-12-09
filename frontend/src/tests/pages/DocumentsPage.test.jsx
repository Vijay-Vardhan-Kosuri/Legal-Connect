import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AuthProvider } from "../../context/AuthContext";
import { ToastProvider } from "../../context/ToastContext";
import DocumentsPage from "../../pages/DocumentsPage";

test("renders DocumentsPage", () => {
  render(
    <MemoryRouter>
      <AuthProvider>
        <ToastProvider>
          <DocumentsPage />
        </ToastProvider>
      </AuthProvider>
    </MemoryRouter>
  );
  expect(screen.getAllByText(/Confidential Document Vault/i).length).toBeGreaterThan(0);
});
