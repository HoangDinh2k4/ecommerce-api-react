import React, { useEffect, useState } from 'react';

import { createOrder, fetchProducts } from './api';

const styles = {
  page: {
    fontFamily: 'Arial, sans-serif',
    maxWidth: '1100px',
    margin: '0 auto',
    padding: '24px',
    color: '#1f2937',
  },
  header: {
    marginBottom: '24px',
  },
  main: {
    display: 'grid',
    gridTemplateColumns: '6fr 4fr',
    gap: '24px',
  },
  leftColumn: {
    minWidth: 0,
  },
  rightColumn: {
    minWidth: 0,
  },
  card: {
    background: '#ffffff',
    border: '1px solid #e5e7eb',
    borderRadius: '12px',
    padding: '16px',
    marginBottom: '24px',
    boxShadow: '0 4px 20px rgba(15, 23, 42, 0.06)',
  },
  grid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))',
    gap: '12px',
    marginBottom: '12px',
  },
  input: {
    width: '100%',
    padding: '10px 12px',
    borderRadius: '8px',
    border: '1px solid #d1d5db',
    boxSizing: 'border-box',
  },
  searchRow: {
    display: 'flex',
    gap: '10px',
    marginBottom: '12px',
  },
  searchInput: {
    flex: 1,
    padding: '10px 12px',
    borderRadius: '8px',
    border: '1px solid #d1d5db',
    boxSizing: 'border-box',
  },
  button: {
    background: '#ee4d2d',
    color: '#ffffff',
    border: 'none',
    borderRadius: '8px',
    padding: '10px 16px',
    cursor: 'pointer',
    fontWeight: '600',
  },
  paginationRow: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginTop: '14px',
    gap: '12px',
  },
  paginationButtons: {
    display: 'flex',
    gap: '8px',
  },
  pageText: {
    margin: 0,
    color: '#6b7280',
    fontSize: '14px',
  },
  table: {
    width: '100%',
    borderCollapse: 'collapse',
  },
  th: {
    textAlign: 'left',
    borderBottom: '1px solid #e5e7eb',
    padding: '10px 8px',
    background: '#f9fafb',
  },
  td: {
    borderBottom: '1px solid #f3f4f6',
    padding: '10px 8px',
    verticalAlign: 'top',
  },
};

function App() {
  const [products, setProducts] = useState([]);
  const [orders, setOrders] = useState([]);
  const [skip, setSkip] = useState(0);
  const [limit] = useState(10);
  const [searchInput, setSearchInput] = useState('');
  const [searchKeyword, setSearchKeyword] = useState('');
  const [formData, setFormData] = useState({
    product_id: '',
    quantity: 1,
    user_id: '',
  });
  const selectedProduct = products.find((p) => p.id === Number(formData.product_id));
  const isOutOfStock = selectedProduct && selectedProduct.stock_quantity <= 0;

  async function loadProducts(currentSkip, currentSearch) {
    try {
      const data = await fetchProducts(currentSkip, limit, currentSearch);
      setProducts(data);
    } catch (error) {
      console.error(error);
    }
  }

  useEffect(() => {
    loadProducts(skip, searchKeyword);
  }, [skip]);

  function handleSearch() {
    const keyword = searchInput.trim();
    setSearchKeyword(keyword);
    setSkip(0);
    loadProducts(0, keyword);
  }

  function handleNextPage() {
    setSkip((current) => current + 10);
  }

  function handlePrevPage() {
    setSkip((current) => (current > 0 ? current - 10 : 0));
  }

  function handleChange(event) {
    const { name, value } = event.target;
    setFormData((current) => ({ ...current, [name]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();

    const idempotencyKey = `${Date.now()}-${Math.random().toString(36).slice(2, 10)}`;
    const orderData = {
      product_id: Number(formData.product_id),
      quantity: Number(formData.quantity),
      user_id: Number(formData.user_id),
    };

    try {
      const createdOrder = await createOrder(orderData, idempotencyKey);
      setOrders((current) => [createdOrder, ...current]);
      alert('Order created successfully');
      await loadProducts(skip, searchKeyword);
      setFormData({ product_id: '', quantity: 1, user_id: '' });
    } catch (error) {
      alert(error.message);
    }
  }

  return (
    <div style={styles.page}>
      <header style={styles.header}>
        <h1 style={{ margin: 0, color: '#ee4d2d' }}>E-commerce Demo</h1>
        <p style={{ marginTop: '8px', color: '#6b7280' }}>
          React frontend consuming the FastAPI backend.
        </p>
      </header>

      <main style={styles.main}>
        <div style={styles.leftColumn}>
          <section style={styles.card}>
            <h2 style={{ marginTop: 0 }}>Products</h2>

            <div style={styles.searchRow}>
              <input
                style={styles.searchInput}
                type="text"
                placeholder="Search products..."
                value={searchInput}
                onChange={(event) => setSearchInput(event.target.value)}
              />
              <button
                style={styles.button}
                type="button"
                onClick={handleSearch}
                onMouseEnter={(event) => {
                  event.currentTarget.style.background = '#d73d1c';
                }}
                onMouseLeave={(event) => {
                  event.currentTarget.style.background = '#ee4d2d';
                }}
              >
                Search
              </button>
            </div>

            <table style={styles.table}>
              <thead>
                <tr>
                  <th style={styles.th}>ID</th>
                  <th style={styles.th}>Name</th>
                  <th style={styles.th}>Price</th>
                  <th style={styles.th}>Stock</th>
                </tr>
              </thead>
              <tbody>
                {products.map((product) => (
                  <tr key={product.id}>
                    <td style={styles.td}>{product.id}</td>
                    <td style={styles.td}>{product.name}</td>
                    <td style={styles.td}>{product.price}</td>
                    <td style={styles.td}>{product.stock_quantity}</td>
                  </tr>
                ))}
              </tbody>
            </table>

            <div style={styles.paginationRow}>
              <p style={styles.pageText}>Showing items {skip + 1} - {skip + limit}</p>
              <div style={styles.paginationButtons}>
                <button
                  style={styles.button}
                  type="button"
                  onClick={handlePrevPage}
                  onMouseEnter={(event) => {
                    event.currentTarget.style.background = '#d73d1c';
                  }}
                  onMouseLeave={(event) => {
                    event.currentTarget.style.background = '#ee4d2d';
                  }}
                >
                  Previous
                </button>
                <button
                  style={styles.button}
                  type="button"
                  onClick={handleNextPage}
                  onMouseEnter={(event) => {
                    event.currentTarget.style.background = '#d73d1c';
                  }}
                  onMouseLeave={(event) => {
                    event.currentTarget.style.background = '#ee4d2d';
                  }}
                >
                  Next
                </button>
              </div>
            </div>
          </section>
        </div>

        <div style={styles.rightColumn}>
          <section style={styles.card}>
            <h2 style={{ marginTop: 0 }}>Create Order</h2>
            <form onSubmit={handleSubmit}>
              <div style={styles.grid}>
                <input
                  style={styles.input}
                  type="number"
                  name="product_id"
                  placeholder="Product ID"
                  value={formData.product_id}
                  onChange={handleChange}
                  required
                />
                <input
                  style={styles.input}
                  type="number"
                  name="quantity"
                  placeholder="Quantity"
                  value={formData.quantity}
                  onChange={handleChange}
                  min="1"
                  max={selectedProduct ? selectedProduct.stock_quantity : ''}
                  disabled={isOutOfStock}
                  required
                />
                <input
                  style={styles.input}
                  type="number"
                  name="user_id"
                  placeholder="User ID"
                  value={formData.user_id}
                  onChange={handleChange}
                  required
                />
              </div>
              <button
                style={styles.button}
                type="submit"
                disabled={isOutOfStock}
                onMouseEnter={(event) => {
                  event.currentTarget.style.background = '#d73d1c';
                }}
                onMouseLeave={(event) => {
                  event.currentTarget.style.background = '#ee4d2d';
                }}
              >
                {isOutOfStock ? 'Out of Stock' : 'Submit Order'}
              </button>
            </form>
          </section>

          <section style={styles.card}>
            <h2 style={{ marginTop: 0 }}>Recent Orders</h2>
            <ul style={{ margin: 0, paddingLeft: '18px' }}>
              {orders.map((order) => (
                <li key={order.id}>
                  Order #{order.id} - Product {order.product_id} - Qty {order.quantity}
                </li>
              ))}
            </ul>
          </section>
        </div>
      </main>
    </div>
  );
}

export default App;
