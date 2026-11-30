import http from "./http";

export const salesApi = {
  getSales() {
    return http.get("/api/v1/sales");
  },

  getSummary() {
    return http.get("/api/v1/sales/summary");
  },
};
