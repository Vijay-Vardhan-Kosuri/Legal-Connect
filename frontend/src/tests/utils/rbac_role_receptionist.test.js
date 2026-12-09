import { getNavForRole } from "../../utils/rbac";
test("returns non-empty navigation for RECEPTIONIST", () => {
  const items = getNavForRole("RECEPTIONIST");
  expect(items.length).toBeGreaterThan(0);
  expect(items.some((i) => i.path === "/dashboard")).toBe(true);
});
