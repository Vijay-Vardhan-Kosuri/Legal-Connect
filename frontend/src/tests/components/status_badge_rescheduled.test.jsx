import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for RESCHEDULED", () => {
  render(<StatusBadge status="RESCHEDULED" />);
  expect(screen.getByText("RESCHEDULED")).toBeInTheDocument();
});
