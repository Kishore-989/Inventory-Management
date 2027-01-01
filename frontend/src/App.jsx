import React, { useEffect, useState } from "react";
import api from "./api";

export default function App() {
  const [credentials, setCredentials] = useState({ username: "", password: "" });
  const [loggedIn, setLoggedIn] = useState(Boolean(localStorage.getItem("access")));
  const [products, setProducts] = useState([]);
  const [form, setForm] = useState({ name: "", sku: "", category: "", price: "", stock_quantity: "0", description: "" });
  const [categories, setCategories] = useState([]);
  const [error, setError] = useState("");

  async function login(e) {
    e.preventDefault(); setError("");
    try {
      const response = await api.post("token/", credentials);
      localStorage.setItem("access", response.data.access);
      localStorage.setItem("refresh", response.data.refresh);
      setLoggedIn(true);
    } catch { setError("Login failed. Check your username and password."); }
  }

  async function loadData() {
    try {
      const [p, c] = await Promise.all([api.get("products/"), api.get("categories/")]);
      setProducts(p.data); setCategories(c.data);
      if (c.data.length && !form.category) setForm(f => ({ ...f, category: String(c.data[0].id) }));
    } catch { setError("Could not load data. Check that the backend is running and you are logged in."); }
  }

  useEffect(() => { if (loggedIn) loadData(); }, [loggedIn]);

  async function addProduct(e) {
    e.preventDefault(); setError("");
    try {
      await api.post("products/", { ...form, category: Number(form.category), price: Number(form.price), stock_quantity: Number(form.stock_quantity) });
      setForm({ name: "", sku: "", category: categories[0] ? String(categories[0].id) : "", price: "", stock_quantity: "0", description: "" });
      loadData();
    } catch (err) { setError(JSON.stringify(err.response?.data || "Unable to save product")); }
  }

  function logout() {
    localStorage.removeItem("access"); localStorage.removeItem("refresh");
    setLoggedIn(false); setProducts([]);
  }

  if (!loggedIn) return <main className="login panel">
    <h1>Inventory Manager</h1><p>Sign in to manage products and stock.</p>
    <form onSubmit={login}>
      <input placeholder="Username" value={credentials.username} onChange={e => setCredentials({...credentials, username:e.target.value})} required />
      <input type="password" placeholder="Password" value={credentials.password} onChange={e => setCredentials({...credentials, password:e.target.value})} required />
      <button>Sign in</button>
    </form>{error && <p className="error">{error}</p>}
  </main>;

  return <main className="container">
    <header><div><h1>Inventory Manager</h1><p>Products and stock overview</p></div><button className="secondary" onClick={logout}>Log out</button></header>
    {error && <p className="error">{error}</p>}
    <section className="panel">
      <h2>Add product</h2>
      <form className="product-form" onSubmit={addProduct}>
        <input placeholder="Product name" value={form.name} onChange={e=>setForm({...form,name:e.target.value})} required />
        <input placeholder="SKU" value={form.sku} onChange={e=>setForm({...form,sku:e.target.value})} required />
        <select value={form.category} onChange={e=>setForm({...form,category:e.target.value})} required>
          <option value="">Select category</option>{categories.map(c=><option key={c.id} value={c.id}>{c.name}</option>)}
        </select>
        <input type="number" min="0" step="0.01" placeholder="Price" value={form.price} onChange={e=>setForm({...form,price:e.target.value})} required />
        <input type="number" min="0" placeholder="Stock quantity" value={form.stock_quantity} onChange={e=>setForm({...form,stock_quantity:e.target.value})} required />
        <input placeholder="Description (optional)" value={form.description} onChange={e=>setForm({...form,description:e.target.value})} />
        <button disabled={!categories.length}>Save product</button>
      </form>
      {!categories.length && <p className="hint">Create a category in Django Admin first: /admin/</p>}
    </section>
    <section className="panel">
      <h2>Products ({products.length})</h2>
      <div className="table-wrap"><table><thead><tr><th>Product</th><th>SKU</th><th>Category</th><th>Price</th><th>Available stock</th></tr></thead>
      <tbody>{products.map(p=><tr key={p.id}><td>{p.name}</td><td>{p.sku}</td><td>{p.category_name}</td><td>₹{p.price}</td><td>{p.stock_quantity}</td></tr>)}</tbody></table></div>
    </section>
  </main>;
}
