import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for PENDING", () => {
  render(<StatusBadge status="PENDING" />);
  expect(screen.getByText("PENDING")).toBeInTheDocument();
});
