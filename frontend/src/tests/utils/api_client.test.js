import api from "../../services/api";
test("api client has baseURL configured", () => {
  expect(api.defaults.baseURL).toBeTruthy();
});
