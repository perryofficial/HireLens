
const API_BASE_URL = "http://127.0.0.1:5000/api/v1/auth";

export interface User {
  id: number;
  full_name: string;
  email: string;
}

interface AuthResponse {
  success: boolean;
  message: string;
  user: User;
  access_token?: string;
}

interface ApiError {
  success: boolean;
  message?: string;
  errors?: Record<string, string[]>;
}

async function request<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  const data = await response.json();

  if (!response.ok) {
    const errorData = data as ApiError;

    throw new Error(
      errorData.message ||
      JSON.stringify(errorData.errors) ||
      "Something went wrong"
    );
  }

  return data as T;
}

export async function registerUser(
  fullName: string,
  email: string,
  password: string
): Promise<AuthResponse> {
  return request<AuthResponse>("/register", {
    method: "POST",
    body: JSON.stringify({
      full_name: fullName,
      email,
      password,
    }),
  });
}

export async function loginUser(
  email: string,
  password: string
): Promise<AuthResponse> {
  return request<AuthResponse>("/login", {
    method: "POST",
    body: JSON.stringify({
      email,
      password,
    }),
  });
}

export async function getCurrentUser(
  token: string
): Promise<{ success: boolean; user: User }> {
  return request("/me", {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
}
