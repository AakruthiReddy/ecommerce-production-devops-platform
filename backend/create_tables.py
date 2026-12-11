from app.core.database import Base, engine
from app.models.product import Product
from app.models.user import User
from app.models.cart import CartItem
from app.models.order import Order, OrderItem

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")