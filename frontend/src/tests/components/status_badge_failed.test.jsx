import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for FAILED", () => {
  render(<StatusBadge status="FAILED" />);
  expect(screen.getByText("FAILED")).toBeInTheDocument();
});
