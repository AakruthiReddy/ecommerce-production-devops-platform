from app.core.database import SessionLocal
from app.models.product import Product

products = [
    Product(id=1, name="Premium Wireless Headphones", category="Electronics", price=89.99, description="High-quality wireless headphones with immersive sound.", emoji="🎧"),
    Product(id=2, name="Smart Watch Pro", category="Electronics", price=129.99, description="A stylish smartwatch with fitness tracking.", emoji="⌚"),
    Product(id=3, name="Classic Cotton T-Shirt", category="Fashion", price=24.99, description="Comfortable everyday cotton t-shirt.", emoji="👕"),
    Product(id=4, name="Running Sneakers", category="Fashion", price=74.99, description="Lightweight sneakers for everyday running.", emoji="👟"),
    Product(id=5, name="Modern Desk Lamp", category="Home", price=39.99, description="Minimal desk lamp for your workspace.", emoji="💡"),
    Product(id=6, name="Ceramic Coffee Mug", category="Home", price=14.99, description="A durable ceramic mug for your daily coffee.", emoji="☕"),
    Product(id=7, name="Travel Backpack", category="Accessories", price=54.99, description="Spacious backpack for work and travel.", emoji="🎒"),
    Product(id=8, name="Sunglasses", category="Accessories", price=29.99, description="Classic sunglasses with a modern design.", emoji="🕶️"),
]

db = SessionLocal()

try:
    for product in products:
        existing = db.query(Product).filter(Product.id == product.id).first()
        if not existing:
            db.add(product)

    db.commit()
    print("Successfully seeded ShopSphere products!")

finally:
    db.close()
