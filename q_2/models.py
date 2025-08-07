from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Restaurant(Base):
    __tablename__ = 'restaurants'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    menu_items = relationship("MenuItem", back_populates="restaurant")
    
    def __repr__(self):
        return f"<Restaurant(id={self.id}, name={self.name}, location={self.location})>"

class MenuItem(Base):
    __tablename__ = 'menu_items'
    
    id = Column(Integer, primary_key=True)
    restaurant_id = Column(Integer, ForeignKey('restaurants.id'), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    available = Column(Integer, default=1)  # 1 for available, 0 for not available
    created_at = Column(DateTime, default=datetime.utcnow)
    
    restaurant = relationship("Restaurant", back_populates="menu_items")
    
    def __repr__(self):
        return f"<MenuItem(id={self.id}, name={self.name}, price={self.price}, available={self.available})>"

class Inventory(Base):
    __tablename__ = 'inventory'
    
    id = Column(Integer, primary_key=True)
    menu_item_id = Column(Integer, ForeignKey('menu_items.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    last_updated = Column(DateTime, default=datetime.utcnow)
    
    menu_item = relationship("MenuItem")
    
    def __repr__(self):
        return f"<Inventory(id={self.id}, menu_item_id={self.menu_item_id}, quantity={self.quantity})>"

class Order(Base):
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    restaurant_id = Column(Integer, ForeignKey('restaurants.id'), nullable=False)
    total_amount = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    restaurant = relationship("Restaurant")
    
    def __repr__(self):
        return f"<Order(id={self.id}, restaurant_id={self.restaurant_id}, total_amount={self.total_amount})>"