import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for REJECTED", () => {
  render(<StatusBadge status="REJECTED" />);
  expect(screen.getByText("REJECTED")).toBeInTheDocument();
});
