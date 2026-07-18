const BASE_URL = 'http://localhost:8000/api/v1';

export async function fetchProducts(skip = 0, limit = 10, search = '') {
  const response = await fetch(
    `${BASE_URL}/products/?skip=${skip}&limit=${limit}${search ? `&search=${encodeURIComponent(search)}` : ''}`,
  );

  if (!response.ok) {
    throw new Error('Failed to fetch products');
  }

  return response.json();
}

export async function createOrder(orderData, idempotencyKey) {
  const response = await fetch(`${BASE_URL}/orders/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'idempotency-key': idempotencyKey,
    },
    body: JSON.stringify(orderData),
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => ({}));
    throw new Error(errorBody.detail || 'Failed to create order');
  }

  return response.json();
}