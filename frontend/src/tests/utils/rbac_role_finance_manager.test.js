import { getNavForRole } from "../../utils/rbac";
test("returns non-empty navigation for FINANCE_MANAGER", () => {
  const items = getNavForRole("FINANCE_MANAGER");
  expect(items.length).toBeGreaterThan(0);
  expect(items.some((i) => i.path === "/dashboard")).toBe(true);
});
