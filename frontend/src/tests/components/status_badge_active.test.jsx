import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for ACTIVE", () => {
  render(<StatusBadge status="ACTIVE" />);
  expect(screen.getByText("ACTIVE")).toBeInTheDocument();
});
