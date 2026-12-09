import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for REFUNDED", () => {
  render(<StatusBadge status="REFUNDED" />);
  expect(screen.getByText("REFUNDED")).toBeInTheDocument();
});
