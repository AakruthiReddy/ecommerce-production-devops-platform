
import { useEffect, useMemo, useState } from "react";
import "./App.css";
import { getProducts } from "./services/api";

function App() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [cart, setCart] = useState([]);
  const [cartOpen, setCartOpen] = useState(false);

  useEffect(() => {
    async function loadProducts() {
      try {
        setLoading(true);
        setError("");
        const data = await getProducts();
        setProducts(data);
      } catch (err) {
        setError("Unable to load products. Please check that the backend is running.");
        console.error(err);
      } finally {
        setLoading(false);
      }
    }

    loadProducts();
  }, []);

  const categories = useMemo(
    () => ["All", ...new Set(products.map((product) => product.category))],
    [products]
  );

  const filteredProducts = useMemo(() => {
    return products.filter((product) => {
      const matchesSearch =
        product.name.toLowerCase().includes(search.toLowerCase()) ||
        product.category.toLowerCase().includes(search.toLowerCase());

      const matchesCategory =
        selectedCategory === "All" ||
        product.category === selectedCategory;

      return matchesSearch && matchesCategory;
    });
  }, [products, search, selectedCategory]);

  const cartCount = cart.reduce((total, item) => total + item.quantity, 0);

  const cartTotal = cart.reduce(
    (total, item) => total + Number(item.price) * item.quantity,
    0
  );

  function addToCart(product) {
    setCart((currentCart) => {
      const existing = currentCart.find((item) => item.id === product.id);

      if (existing) {
        return currentCart.map((item) =>
          item.id === product.id
            ? { ...item, quantity: item.quantity + 1 }
            : item
        );
      }

      return [...currentCart, { ...product, quantity: 1 }];
    });
  }

  function updateQuantity(productId, change) {
    setCart((currentCart) =>
      currentCart
        .map((item) =>
          item.id === productId
            ? { ...item, quantity: item.quantity + change }
            : item
        )
        .filter((item) => item.quantity > 0)
    );
  }

  function checkout() {
    alert("Checkout is currently simulated. No real payment will be processed.");
  }

  return (
    <div className="app">
      <div className="announcement">
        Welcome to ShopSphere — Discover products you'll love
      </div>

      <nav className="navbar">
        <div className="logo">ShopSphere<span>.</span></div>

        <button className="cart-button" onClick={() => setCartOpen(true)}>
          🛒 Cart <span className="cart-count">{cartCount}</span>
        </button>
      </nav>

      <section className="hero">
        <div className="hero-content">
          <p className="eyebrow">YOUR EVERYDAY MARKETPLACE</p>
          <h1>Shopping made simple. Life made better.</h1>
          <p className="hero-description">
            Explore quality products across electronics, fashion, accessories,
            and home essentials — all in one place.
          </p>
          <button
            className="primary-button"
            onClick={() =>
              document.getElementById("products")?.scrollIntoView({
                behavior: "smooth",
              })
            }
          >
            Explore Products →
          </button>
        </div>

        <div className="hero-art">
          <div className="hero-circle">🛍️</div>
          <div className="floating-card">✨ Find your favorites</div>
        </div>
      </section>

      <section className="benefits">
        <div>🚚 Free Shipping</div>
        <div>🔒 Secure Shopping</div>
        <div>⭐ Quality Products</div>
        <div>💬 Customer Support</div>
      </section>

      <section className="products-section" id="products">
        <div className="section-heading">
          <div>
            <p className="eyebrow">OUR COLLECTION</p>
            <h2>Explore Products</h2>
          </div>

          <div className="search-box">
            <input
              type="text"
              placeholder="Search products..."
              value={search}
              onChange={(event) => setSearch(event.target.value)}
            />
          </div>
        </div>

        <div className="categories">
          {categories.map((category) => (
            <button
              key={category}
              className={`category ${
                selectedCategory === category ? "active" : ""
              }`}
              onClick={() => setSelectedCategory(category)}
            >
              {category}
            </button>
          ))}
        </div>

        {loading && <p className="empty-message">Loading products...</p>}

        {!loading && error && (
          <div className="empty-message">
            <p>{error}</p>
            <button className="primary-button" onClick={() => window.location.reload()}>
              Try Again
            </button>
          </div>
        )}

        {!loading && !error && (
          <div className="product-grid">
            {filteredProducts.map((product) => (
              <article className="product-card" key={product.id}>
                <div className={`product-art art-${product.id}`}>
                  <span>{product.emoji || "📦"}</span>
                </div>

                <div className="product-info">
                  <p className="eyebrow">{product.category}</p>
                  <h3>{product.name}</h3>
                  <p>{product.description || "A great addition to your collection."}</p>

                  <div className="rating">⭐ New arrival</div>

                  <div className="product-bottom">
                    <strong>${Number(product.price).toFixed(2)}</strong>
                    <button
                      className="primary-button"
                      onClick={() => addToCart(product)}
                    >
                      Add to Cart
                    </button>
                  </div>
                </div>
              </article>
            ))}

            {filteredProducts.length === 0 && (
              <p className="empty-message">No products found.</p>
            )}
          </div>
        )}
      </section>

      <section className="about-section">
        <p className="eyebrow">ABOUT SHOPSPHERE</p>
        <h2>A better way to shop online.</h2>
        <p>
          ShopSphere brings everyday shopping into one convenient experience.
          Browse, discover, and add your favorite products to your cart.
        </p>
      </section>

      <footer>
        <div className="logo">ShopSphere<span>.</span></div>
        <p>© 2026 ShopSphere. Built as an E-Commerce DevOps Platform project.</p>
      </footer>

      {cartOpen && (
        <div className="cart-overlay" onClick={() => setCartOpen(false)}>
          <div className="cart-panel" onClick={(event) => event.stopPropagation()}>
            <div className="cart-header">
              <h2>Your Shopping Cart</h2>
              <button onClick={() => setCartOpen(false)}>✕</button>
            </div>

            {cart.length === 0 ? (
              <p className="empty-message">Your cart is empty.</p>
            ) : (
              <>
                {cart.map((item) => (
                  <div className="cart-item" key={item.id}>
                    <div className="cart-emoji">{item.emoji || "📦"}</div>

                    <div className="cart-item-info">
                      <h4>{item.name}</h4>
                      <p>${Number(item.price).toFixed(2)}</p>

                      <div className="quantity">
                        <button onClick={() => updateQuantity(item.id, -1)}>
                          −
                        </button>
                        <span>{item.quantity}</span>
                        <button onClick={() => updateQuantity(item.id, 1)}>
                          +
                        </button>
                      </div>
                    </div>
                  </div>
                ))}

                <div className="cart-total">
                  <span>Total</span>
                  <strong>${cartTotal.toFixed(2)}</strong>
                </div>

                <button className="checkout-button" onClick={checkout}>
                  Proceed to Checkout
                </button>
              </>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
