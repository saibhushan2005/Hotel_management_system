from fastapi import FastAPI,Request,Form,Depends
from database import engine,Base
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from dependencies import get_db
from fastapi.responses import RedirectResponse
from models import Room,Customer,Booking
from datetime import date


Base.metadata.create_all(bind=engine)


templates=Jinja2Templates(
    directory="templates"
)

app=FastAPI()


@app.get("/")
def home(req: Request, db: Session = Depends(get_db)):

    rooms = db.query(Room).all()

    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={
            "rooms": rooms
        }
    )

#all room and home page

@app.get("/room_add")
def room_add(req: Request):
    
    return templates.TemplateResponse(
        request=req,
        name="room_add.html",
        context={}
    )
#add room
@app.post("/room_add")
def create_room(room_number: int = Form(),room_type: str = Form(),price: float = Form(),status: str = Form(),db: Session = Depends(get_db)):
    new_room = Room(
        room_number=room_number,
        room_type=room_type,
        price=price,
        status=status
    )

    db.add(new_room)
    db.commit()
    db.refresh(new_room)
    return RedirectResponse(url="/",status_code=303)

#edit room
@app.get("/room_edit/{room_id}")
def edit_room(
    room_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    room = db.query(Room).filter(Room.id == room_id).first()

    if room is None:
        return {"message": "Room not found"}

    return templates.TemplateResponse(
        request=request,
        name="edit.html",
        context={"room": room}
    )


@app.post("/room_edit/{room_id}")
def update_room(
    room_id: int,
    room_number: int = Form(),
    room_type: str = Form(),
    price: float = Form(),
    status: str = Form(),
    db: Session = Depends(get_db)
):
    room = db.query(Room).filter(Room.id == room_id).first()

    if room is None:
        return {"message": "Room not found"}

    room.room_number = room_number
    room.room_type = room_type
    room.price = price
    room.status = status

    db.commit()

    return RedirectResponse(
        url="/",
        status_code=303
    )

#delete room
@app.post("/room_delete/{room_id}")
def delete_room(
    room_id: int,
    db: Session = Depends(get_db)
):
    room = db.query(Room).filter(Room.id == room_id).first()

    if room is None:
        return {"message": "Room not found"}

    db.delete(room)
    db.commit()

    return RedirectResponse(url="/",status_code=303)


# DISPLAY ALL CUSTOMERS

@app.get("/customers")
def customers_page(
    request: Request,
    db: Session = Depends(get_db)
):

    customers = db.query(Customer).all()

    return templates.TemplateResponse(
        request=request,
        name="customers.html",
        context={
            "customers": customers
        }
    )


# Display Add Customer Page
@app.get("/customer_add")
def customer_add(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="customer_add.html",
        context={}
    )


@app.post("/customer_add")
def create_customer(name: str = Form(),email: str = Form(),phone: str = Form(),address: str = Form(),db: Session = Depends(get_db)
):
    new_customer = Customer(
        name=name,
        email=email,
        phone=phone,
        address=address
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return RedirectResponse(
    url="/customers",
    status_code=303
)

#custmer edit

# DISPLAY EDIT CUSTOMER PAGE
@app.get("/customer_edit/{customer_id}")
def edit_customer(
    customer_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        return {"message": "Customer not found"}

    return templates.TemplateResponse(
        request=request,
        name="customer_edit.html",
        context={
            "customer": customer
        }
    )


# UPDATE CUSTOMER DETAILS
@app.post("/customer_edit/{customer_id}")
def update_customer(
    customer_id: int,
    name: str = Form(),
    email: str = Form(),
    phone: str = Form(),
    address: str = Form(),
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        return {"message": "Customer not found"}

    customer.name = name
    customer.email = email
    customer.phone = phone
    customer.address = address

    db.commit()

    return RedirectResponse(
        url="/customers",
        status_code=303
    )

#delete customer

@app.post("/customer_delete/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        return {"message": "Customer not found"}
    db.delete(customer)
    db.commit()
    return RedirectResponse(url="/customers", status_code=303)


# DISPLAY ALL BOOKINGS PAGE
@app.get("/bookings")
def bookings_page(
    request: Request,
    db: Session = Depends(get_db)
):
    bookings = db.query(Booking).all()

    return templates.TemplateResponse(
        request=request,
        name="bookings.html",
        context={"bookings": bookings}
    )

# GET - ADD BOOKING PAGE
@app.get("/booking_add")
def booking_add(request: Request, db: Session = Depends(get_db)):
    customers = db.query(Customer).all()

    rooms = db.query(Room).filter(
        Room.status == "Available"
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="booking_add.html",
        context={
            "customers": customers,
            "rooms": rooms
        }
    )


# POST - SAVE BOOKING
@app.post("/booking_add")
def create_booking(
    customer_id: int = Form(...),
    room_id: int = Form(...),
    check_in: date = Form(...),
    check_out: date = Form(...),
    db: Session = Depends(get_db)
):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if customer is None:
        return {"message": "Customer not found"}

    if room is None or room.status != "Available":
        return {"message": "Room is not available"}

    if check_out <= check_in:
        return {"message": "Invalid check-out date"}

    nights = (check_out - check_in).days

    total_amount = nights * room.price

    new_booking = Booking(
        customer_id=customer_id,
        room_id=room_id,
        check_in=check_in,
        check_out=check_out,
        total_amount=total_amount,
        status="Booked"
    )

    db.add(new_booking)

    room.status = "Booked"

    db.commit()

    return RedirectResponse(
    url="/bookings",
    status_code=303
)



# EDIT BOOKING - GET
@app.get("/booking_edit/{booking_id}")
def edit_booking(
    booking_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        return RedirectResponse(
            url="/bookings",
            status_code=303
        )

    customers = db.query(Customer).all()

    rooms = db.query(Room).filter(
        (Room.status == "Available") |
        (Room.id == booking.room_id)
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="booking_edit.html",
        context={
            "booking": booking,
            "customers": customers,
            "rooms": rooms
        }
    )


# EDIT BOOKING - POST
@app.post("/booking_edit/{booking_id}")
def update_booking(
    booking_id: int,
    customer_id: int = Form(...),
    room_id: int = Form(...),
    check_in: date = Form(...),
    check_out: date = Form(...),
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        return RedirectResponse(
            url="/bookings",
            status_code=303
        )

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        return {"message": "Customer not found"}

    room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if room is None:
        return {"message": "Room not found"}

    if check_out <= check_in:
        return {"message": "Check-out date must be after check-in date"}

    if room_id != booking.room_id and room.status != "Available":
        return {"message": "Selected room is not available"}

    # Calculate total amount
    nights = (check_out - check_in).days
    total_amount = nights * room.price

    # Update room availability
    if room_id != booking.room_id:

        old_room = db.query(Room).filter(
            Room.id == booking.room_id
        ).first()

        if old_room:
            old_room.status = "Available"

        room.status = "Booked"

    # Update booking details
    booking.customer_id = customer_id
    booking.room_id = room_id
    booking.check_in = check_in
    booking.check_out = check_out
    booking.total_amount = total_amount

    db.commit()

    return RedirectResponse(
        url="/bookings",
        status_code=303
    )


# DELETE BOOKING
@app.post("/booking_delete/{booking_id}")
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        return {"message": "Booking not found"}

    # Get the booked room
    room = db.query(Room).filter(
        Room.id == booking.room_id
    ).first()

    # Make the room available again
    if room:
        room.status = "Available"

    # Delete booking
    db.delete(booking)
    db.commit()

    return RedirectResponse(
    url="/bookings",
    status_code=303
)

