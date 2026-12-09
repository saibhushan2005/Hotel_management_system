from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from database import Base
from sqlalchemy.orm import relationship



class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    room_number = Column(Integer, unique=True)
    room_type = Column(String)
    price = Column(Float)
    status = Column(String, default="Available")


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    phone = Column(String)
    address = Column(String)



class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    room_id = Column(Integer, ForeignKey("rooms.id"))
    check_in = Column(Date)
    check_out = Column(Date)
    total_amount = Column(Float)
    status = Column(String, default="Booked")

    customer = relationship("Customer")
    room = relationship("Room")


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"))
    amount = Column(Float)
    payment_method = Column(String)
    payment_status = Column(String, default="Pending")
    