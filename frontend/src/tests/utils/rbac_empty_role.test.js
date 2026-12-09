import { getNavForRole } from "../../utils/rbac";
test("returns empty nav for null role", () => {
  expect(getNavForRole(null)).toEqual([]);
});
