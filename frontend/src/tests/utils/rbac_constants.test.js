import { ROLES } from "../../utils/rbac";
test("defines all 7 roles", () => {
  expect(Object.keys(ROLES)).toHaveLength(7);
});
