import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for CANCELLED", () => {
  render(<StatusBadge status="CANCELLED" />);
  expect(screen.getByText("CANCELLED")).toBeInTheDocument();
});
