import { render, screen } from "@testing-library/react";
import EmptyState from "../../components/EmptyState";
test("renders EmptyState", () => {
  render(<EmptyState title="No Records" description="Nothing here" />);
  expect(screen.getByText("No Records")).toBeInTheDocument();
});
