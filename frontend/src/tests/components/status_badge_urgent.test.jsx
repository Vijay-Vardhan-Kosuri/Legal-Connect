import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for URGENT", () => {
  render(<StatusBadge status="URGENT" />);
  expect(screen.getByText("URGENT")).toBeInTheDocument();
});
