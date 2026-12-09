import { render, screen } from "@testing-library/react";
import StatCard from "../../components/StatCard";
test("renders StatCard", () => {
  render(<StatCard title="Active Cases" value="42" />);
  expect(screen.getByText("Active Cases")).toBeInTheDocument();
  expect(screen.getByText("42")).toBeInTheDocument();
});
