import { getNavForRole } from "../../utils/rbac";
test("returns non-empty navigation for LEGAL_ASSISTANT", () => {
  const items = getNavForRole("LEGAL_ASSISTANT");
  expect(items.length).toBeGreaterThan(0);
  expect(items.some((i) => i.path === "/dashboard")).toBe(true);
});
