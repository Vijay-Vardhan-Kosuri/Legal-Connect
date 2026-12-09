import { getNavForRole } from "../../utils/rbac";
test("returns non-empty navigation for SUPER_ADMIN", () => {
  const items = getNavForRole("SUPER_ADMIN");
  expect(items.length).toBeGreaterThan(0);
  expect(items.some((i) => i.path === "/dashboard")).toBe(true);
});
