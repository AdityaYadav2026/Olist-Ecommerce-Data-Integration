
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. PROJECT DIRECTORIES
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

REPORTS_DIR = PROJECT_DIR / "results" / "reports"
GRAPHS_DIR = PROJECT_DIR / "results" / "graphs"

GRAPHS_DIR.mkdir(parents=True, exist_ok=True)

# Consistent professional styling
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "#F7F9FC",
    "axes.edgecolor": "#D5DCE5",
    "axes.titleweight": "bold",
    "axes.titlesize": 15,
    "axes.labelsize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "font.family": "DejaVu Sans",
    "savefig.facecolor": "white"
})


# --------------------------------------------------
# 2. LOAD CSV FILES
# --------------------------------------------------

monthly = pd.read_csv(REPORTS_DIR / "monthly_order_trends.csv")
category = pd.read_csv(REPORTS_DIR / "revenue_by_category.csv")
states = pd.read_csv(REPORTS_DIR / "orders_by_state.csv")
delivery = pd.read_csv(REPORTS_DIR / "delivery_performance.csv")
reviews = pd.read_csv(REPORTS_DIR / "review_distribution.csv")
payments = pd.read_csv(REPORTS_DIR / "payment_method_analysis.csv")
sellers = pd.read_csv(REPORTS_DIR / "top_10_sellers.csv")
status = pd.read_csv(REPORTS_DIR / "order_status_analysis.csv")


print("\nGENERATING COLOURFUL ANALYTICAL GRAPHS")
print("=" * 60)


# --------------------------------------------------
# 3. MONTHLY ORDER TRENDS
# --------------------------------------------------

plt.figure(figsize=(13, 6))

plt.plot(
    monthly["order_month"],
    monthly["total_orders"],
    color="#2563EB",
    marker="o",
    markersize=5,
    linewidth=2.5
)

plt.fill_between(
    range(len(monthly)),
    monthly["total_orders"],
    color="#60A5FA",
    alpha=0.18
)

plt.title("Monthly Order Trends", pad=15)
plt.xlabel("Order Month")
plt.ylabel("Total Orders")
plt.xticks(range(len(monthly)), monthly["order_month"], rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "01_monthly_order_trends.png", dpi=300)
plt.close()

print("1. Monthly order trends graph saved.")


# --------------------------------------------------
# 4. REVENUE BY PRODUCT CATEGORY
# --------------------------------------------------

top_categories = category.nlargest(10, "total_revenue")
top_categories = top_categories.sort_values("total_revenue")

category_colours = [
    "#0F766E", "#0D9488", "#14B8A6", "#2DD4BF",
    "#5EEAD4", "#0E7490", "#0891B2", "#06B6D4",
    "#67E8F9", "#A5F3FC"
]

plt.figure(figsize=(12, 7))

bars = plt.barh(
    top_categories["product_category"],
    top_categories["total_revenue"],
    color=category_colours
)

plt.bar_label(bars, fmt="%.0f", padding=4, fontsize=8)

plt.title("Top 10 Product Categories by Revenue", pad=15)
plt.xlabel("Merchandise Revenue")
plt.ylabel("Product Category")
plt.grid(axis="x", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "02_revenue_by_category.png", dpi=300)
plt.close()

print("2. Revenue by category graph saved.")


# --------------------------------------------------
# 5. ORDERS BY CUSTOMER STATE
# --------------------------------------------------

top_states = states.nlargest(10, "total_orders")
top_states = top_states.sort_values("total_orders")

plt.figure(figsize=(11, 7))

bars = plt.barh(
    top_states["customer_state"],
    top_states["total_orders"],
    color="#8B5CF6"
)

plt.bar_label(bars, padding=4, fontsize=9)

plt.title("Top 10 Brazilian States by Orders", pad=15)
plt.xlabel("Total Orders")
plt.ylabel("Customer State")
plt.grid(axis="x", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "03_orders_by_state.png", dpi=300)
plt.close()

print("3. Orders by state graph saved.")


# --------------------------------------------------
# 6. DELIVERY PERFORMANCE
# --------------------------------------------------

late = int(delivery["late_deliveries"].iloc[0])
on_time = int(delivery["on_time_or_early_deliveries"].iloc[0])

delivery_labels = ["On Time or Early", "Late"]
delivery_values = [on_time, late]

plt.figure(figsize=(9, 7))

bars = plt.bar(
    delivery_labels,
    delivery_values,
    color=["#16A34A", "#F97316"],
    width=0.55
)

plt.bar_label(bars, padding=5, fontsize=10)

plt.title("Delivery Performance", pad=15)
plt.xlabel("Delivery Status")
plt.ylabel("Number of Deliveries")
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "04_delivery_performance.png", dpi=300)
plt.close()

print("4. Delivery performance graph saved.")


# --------------------------------------------------
# 7. CUSTOMER REVIEW DISTRIBUTION
# --------------------------------------------------

review_colours = plt.cm.RdYlGn(
    [i / max(len(reviews) - 1, 1) for i in range(len(reviews))]
)

# Format average review scores to two decimal places
review_labels = reviews["review_score"].map(
    lambda score: f"{score:.2f}".rstrip("0").rstrip(".")
)

plt.figure(figsize=(11, 6))

bars = plt.bar(
    review_labels,
    reviews["total_orders"],
    color=review_colours
)

plt.bar_label(bars, padding=3, fontsize=8)

plt.title(
    "Distribution of Order-Level Average Review Scores",
    pad=15
)
plt.xlabel("Average Review Score")
plt.ylabel("Number of Orders")
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(
    GRAPHS_DIR / "05_customer_review_distribution.png",
    dpi=300
)

plt.close()

print("5. Customer review distribution graph saved.")


# --------------------------------------------------
# 8. PAYMENT METHOD ANALYSIS
# --------------------------------------------------

payments_sorted = payments.sort_values(
    "total_payment_records",
    ascending=False
)

payment_colours = [
    "#2563EB", "#F59E0B", "#10B981", "#EC4899", "#9CA3AF"
]

plt.figure(figsize=(10, 6))

bars = plt.bar(
    payments_sorted["payment_type"],
    payments_sorted["total_payment_records"],
    color=payment_colours
)

plt.bar_label(bars, padding=4, fontsize=9)

plt.title("Payment Method Usage", pad=15)
plt.xlabel("Payment Method")
plt.ylabel("Number of Payment Records")
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "06_payment_method_analysis.png", dpi=300)
plt.close()

print("6. Payment method graph saved.")


# --------------------------------------------------
# 9. TOP 10 SELLERS BY REVENUE
# --------------------------------------------------

sellers_sorted = sellers.sort_values("total_revenue")

seller_colours = [
    "#7C3AED", "#6D28D9", "#8B5CF6", "#A78BFA",
    "#9333EA", "#C084FC", "#A855F7", "#D8B4FE",
    "#5B21B6", "#4C1D95"
]

plt.figure(figsize=(12, 7))

bars = plt.barh(
    sellers_sorted["seller_id"].str[:12],
    sellers_sorted["total_revenue"],
    color=seller_colours
)

plt.bar_label(bars, fmt="%.0f", padding=4, fontsize=8)

plt.title("Top 10 Sellers by Revenue", pad=15)
plt.xlabel("Merchandise Revenue")
plt.ylabel("Seller ID (First 12 Characters)")
plt.grid(axis="x", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "07_top_10_sellers.png", dpi=300)
plt.close()

print("7. Top 10 sellers graph saved.")


# --------------------------------------------------
# 10. ORDER STATUS ANALYSIS
# --------------------------------------------------

status_sorted = status.sort_values(
    "total_orders",
    ascending=False
)

status_colours = [
    "#16A34A", "#3B82F6", "#F97316", "#EF4444",
    "#A855F7", "#EAB308", "#64748B", "#0D9488"
]

plt.figure(figsize=(11, 6))

bars = plt.bar(
    status_sorted["order_status"],
    status_sorted["total_orders"],
    color=status_colours
)

plt.bar_label(bars, padding=4, fontsize=9)

plt.title("Order Status Distribution", pad=15)
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=25)
plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig(GRAPHS_DIR / "08_order_status_analysis.png", dpi=300)
plt.close()

print("8. Order status graph saved.")


# --------------------------------------------------
# 11. COMPLETION MESSAGE
# --------------------------------------------------

print("\n" + "=" * 60)
print("ALL 8 COLOURFUL GRAPHS GENERATED SUCCESSFULLY.")
print(f"Output directory: {GRAPHS_DIR}")
print("=" * 60)
