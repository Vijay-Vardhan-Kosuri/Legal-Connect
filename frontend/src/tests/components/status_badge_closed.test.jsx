import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for CLOSED", () => {
  render(<StatusBadge status="CLOSED" />);
  expect(screen.getByText("CLOSED")).toBeInTheDocument();
});
