import api from "./api";

export const authApi = {
  login: (payload) => api.post("/auth/login/", payload),
  register: (payload) => api.post("/auth/register/", payload),
  logout: (refresh) => api.post("/auth/logout/", { refresh }),
  me: () => api.get("/auth/me/"),
  updateMe: (payload) => api.patch("/auth/me/", payload),
  changePassword: (payload) => api.post("/auth/change-password/", payload),
  forgotPassword: (email) => api.post("/auth/forgot-password/", { email }),
  resetPassword: (payload) => api.post("/auth/reset-password/", payload),
  listUsers: (params) => api.get("/auth/users/", { params }),
  createUser: (payload) => api.post("/auth/users/", payload),
  suspendUser: (id, reason) => api.post(`/auth/users/${id}/suspend/`, { reason }),
  activateUser: (id) => api.post(`/auth/users/${id}/activate/`),
};

export const rbacApi = {
  listRoles: () => api.get("/rbac/roles/"),
  listPermissions: () => api.get("/rbac/permissions/"),
  updateRolePermissions: (roleId, permission_codenames) =>
    api.put(`/rbac/roles/${roleId}/permissions/`, { permission_codenames }),
};

export const lawyersApi = {
  list: (params) => api.get("/lawyers/", { params }),
  get: (id) => api.get(`/lawyers/${id}/`),
  me: () => api.get("/lawyers/me/"),
  updateMe: (payload) => api.patch("/lawyers/me/", payload),
  pending: () => api.get("/lawyers/pending/"),
  verify: (id, payload) => api.post(`/lawyers/${id}/verify/`, payload),
  specializations: () => api.get("/lawyers/specializations/"),
};

export const appointmentsApi = {
  list: (params) => api.get("/appointments/", { params }),
  create: (payload) => api.post("/appointments/", payload),
  confirm: (id) => api.post(`/appointments/${id}/confirm/`),
  reject: (id, reason) => api.post(`/appointments/${id}/reject/`, { reason }),
  cancel: (id, reason) => api.post(`/appointments/${id}/cancel/`, { reason }),
  reschedule: (id, payload) => api.post(`/appointments/${id}/reschedule/`, payload),
  complete: (id) => api.post(`/appointments/${id}/complete/`),
  availability: (params) => api.get("/appointments/availability/", { params }),
  createSlot: (payload) => api.post("/appointments/availability/", payload),
  deleteSlot: (id) => api.delete(`/appointments/availability/${id}/`),
};

export const casesApi = {
  list: (params) => api.get("/cases/", { params }),
  get: (id) => api.get(`/cases/${id}/`),
  create: (payload) => api.post("/cases/", payload),
  updateStatus: (id, payload) => api.post(`/cases/${id}/update-status/`, payload),
  notes: (id) => api.get(`/cases/${id}/notes/`),
  addNote: (id, payload) => api.post(`/cases/${id}/notes/`, payload),
  assign: (id, payload) => api.post(`/cases/${id}/assign/`, payload),
  categories: () => api.get("/cases/categories/"),
};

export const documentsApi = {
  list: (params) => api.get("/documents/", { params }),
  upload: (formData) =>
    api.post("/documents/", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    }),
  downloadUrl: (id) => `${api.defaults.baseURL}/documents/${id}/download/`,
  accessLogs: (id) => api.get(`/documents/${id}/access-logs/`),
};

export const hearingsApi = {
  list: (params) => api.get("/hearings/", { params }),
  create: (payload) => api.post("/hearings/", payload),
  update: (id, payload) => api.patch(`/hearings/${id}/`, payload),
};

export const messagingApi = {
  conversations: () => api.get("/messaging/conversations/"),
  createConversation: (payload) => api.post("/messaging/conversations/", payload),
  messages: (id) => api.get(`/messaging/conversations/${id}/messages/`),
  sendMessage: (id, payload) => api.post(`/messaging/conversations/${id}/messages/`, payload),
  markRead: (id) => api.post(`/messaging/conversations/${id}/mark-read/`),
};

export const billingApi = {
  payments: (params) => api.get("/payments/", { params }),
  initiatePayment: (payload) => api.post("/payments/initiate/", payload),
  verifyPayment: (id, payload) => api.post(`/payments/${id}/verify/`, payload),
  refunds: () => api.get("/payments/refunds/"),
  requestRefund: (payload) => api.post("/payments/refunds/", payload),
  processRefund: (id, status) => api.post(`/payments/refunds/${id}/process/`, { status }),
  invoices: (params) => api.get("/invoices/", { params }),
  createInvoice: (payload) => api.post("/invoices/", payload),
  invoicePdfUrl: (id) => `${api.defaults.baseURL}/invoices/${id}/pdf/`,
};

export const notificationsApi = {
  list: () => api.get("/notifications/"),
  markRead: (id) => api.post(`/notifications/${id}/read/`),
  markAllRead: () => api.post("/notifications/read-all/"),
};

export const reviewsApi = {
  list: (params) => api.get("/reviews/", { params }),
  create: (payload) => api.post("/reviews/", payload),
  moderate: (id, payload) => api.post(`/reviews/${id}/moderate/`, payload),
};

export const analyticsApi = {
  admin: () => api.get("/analytics/admin/"),
  lawyer: () => api.get("/analytics/lawyer/"),
  client: () => api.get("/analytics/client/"),
  finance: () => api.get("/analytics/finance/"),
};

export const auditApi = {
  logs: (params) => api.get("/audit/logs/", { params }),
  settings: () => api.get("/audit/settings/"),
};
