import { render, screen } from "@testing-library/react";
import StatusBadge from "../../components/StatusBadge";
test("renders badge for CONFIRMED", () => {
  render(<StatusBadge status="CONFIRMED" />);
  expect(screen.getByText("CONFIRMED")).toBeInTheDocument();
});
