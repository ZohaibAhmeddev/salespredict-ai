export function getApiError(error) {
  if (error.code === "ECONNABORTED") {
    return "The request timed out. Please try again.";
  }

  if (error.response) {
    const status = error.response.status;
    const data = error.response.data;

    if (status === 401) {
      return "Please log in to continue.";
    }

    if (status === 403) {
      return "You do not have permission to perform this action.";
    }

    if (status === 404) {
      return "The requested resource was not found.";
    }

    if (status === 422) {
      return "The submitted data is invalid.";
    }

    if (status >= 500) {
      return "The server encountered an error. Please try again.";
    }

    return data?.detail || "The request could not be completed.";
  }

  if (error.request) {
    return "Unable to reach the server. Check your connection.";
  }

  return error.message || "An unexpected error occurred.";
}
