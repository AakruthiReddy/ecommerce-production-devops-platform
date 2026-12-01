const API_BASE_URL = "http://localhost:8000";

export async function getProducts() {
  const response = await fetch(`${API_BASE_URL}/api/products/`);

  if (!response.ok) {
    throw new Error("Failed to fetch products from ShopSphere API");
  }

  return response.json();
}
