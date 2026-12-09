import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders StatusBadge", () => {
  render(<StatusBadge status="APPROVED" />);
  expect(screen.getByText("APPROVED")).toBeInTheDocument();
});
