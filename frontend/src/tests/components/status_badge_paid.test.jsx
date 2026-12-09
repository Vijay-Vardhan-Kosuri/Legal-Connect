import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for PAID", () => {
  render(<StatusBadge status="PAID" />);
  expect(screen.getByText("PAID")).toBeInTheDocument();
});
