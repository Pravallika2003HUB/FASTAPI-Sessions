
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../services/api";
import ProductCard from "../components/ProductCard";

function Products({user}) {
  const [search, setSearch] = useState("");
  const [products, setProducts] = useState([]);
  const [budget, setBudget] = useState("All");
  const [category, setCategory] = useState("All");
  const [sort, setSort] = useState("");

  // Fetch products when the component loads
  useEffect(() => {
    getProducts();
  }, []);

  // Get products from backend
  async function getProducts() {
    try {
      const response = await api.get("/products");
      setProducts(response.data);
    } catch (error) {
      console.error("Could not load products:", error);
    }
  }

  // Delete product
  async function deleteProduct(id) {
    try {
      await api.delete(`/products/${id}`);

      setProducts((currentProducts) =>
        currentProducts.filter(
          (product) => product.id !== id
        )
      );
    } catch (error) {
      console.error("Could not delete product:", error);
      alert("Failed to delete product.");
    }
  }

  // Get unique categories dynamically
  const categoryOptions = [
    ...new Set(
      products
        .map((product) => product.category)
        .filter(Boolean)
    ),
  ].sort();

  // Search and filter products
  const filteredProducts = products.filter((product) => {
    const searchMatch = (product.name || "")
      .toLowerCase()
      .includes(search.toLowerCase());

    const categoryMatch =
      category === "All" ||
      product.category === category;

    const budgetMatch =
      budget === "All" ||
      product.budget === budget;

    return (
      searchMatch &&
      categoryMatch &&
      budgetMatch
    );
  });

  // Sort products by rating
  const finalProducts = [...filteredProducts];

  if (sort === "high") {
    finalProducts.sort(
      (a, b) => Number(b.rating) - Number(a.rating)
    );
  } else if (sort === "low") {
    finalProducts.sort(
      (a, b) => Number(a.rating) - Number(b.rating)
    );
  }

  return (
    <>
  
      <Link to="/add-product" className="view-btn">
        Add Product
      </Link>
      <div className="products-header">
  <h1>Popular Products</h1>
</div>

      <div className="filters">
        {/* Search */}
        <input
          type="text"
          placeholder="Search Product"
          value={search}
          onChange={(event) =>
            setSearch(event.target.value)
          }
        />

        {/* Category Filter */}
        <select
          aria-label="Filter by category"
          value={category}
          onChange={(event) =>
            setCategory(event.target.value)
          }
        >
          <option value="All">All Categories</option>

          {categoryOptions.map((name) => (
            <option key={name} value={name}>
              {name}
            </option>
          ))}
        </select>

        {/* Budget Filter */}
        <select
          aria-label="Filter by budget"
          value={budget}
          onChange={(event) =>
            setBudget(event.target.value)
          }
        >
          <option value="All">All Budgets</option>
          <option value="Low">Low</option>
          <option value="Medium">Medium</option>
          <option value="High">High</option>
        </select>

        {/* Rating Sort */}
        <select
          aria-label="Sort by rating"
          value={sort}
          onChange={(event) =>
            setSort(event.target.value)
          }
        >
          <option value="">Sort Rating</option>
          <option value="high">High To Low</option>
          <option value="low">Low To High</option>
        </select>
      </div>

      {/* Display Products */}
      <div className="products">
        {finalProducts.length > 0 ? (
          finalProducts.map((product) => (
            <ProductCard
              key={product.id}
              product={product}
              user={user}
            />
          ))
        ) : (
          <p>No products found.</p>
        )}
      </div>
    </>
  );
}

export default Products;
