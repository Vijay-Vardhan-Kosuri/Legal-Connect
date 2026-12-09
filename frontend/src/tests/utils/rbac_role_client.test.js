import { getNavForRole } from "../../utils/rbac";
test("returns non-empty navigation for CLIENT", () => {
  const items = getNavForRole("CLIENT");
  expect(items.length).toBeGreaterThan(0);
  expect(items.some((i) => i.path === "/dashboard")).toBe(true);
});
