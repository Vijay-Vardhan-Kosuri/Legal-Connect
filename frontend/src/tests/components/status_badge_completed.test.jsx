import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for COMPLETED", () => {
  render(<StatusBadge status="COMPLETED" />);
  expect(screen.getByText("COMPLETED")).toBeInTheDocument();
});
