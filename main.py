from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from . import models
from .schemas import (
    UserCreate,
    UserResponse,
    Token,
    TrafficCreate,
    TrafficResponse
)
from .auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user
)


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="CyberSentinel",
    description="AI-Powered Network Traffic Anomaly Detection Platform",
    version="1.0.0"
)


# ---------------- HOME ----------------

@app.get("/")
def home():
    return {
        "message": "Welcome to CyberSentinel",
        "status": "online"
    }


# ---------------- HEALTH ----------------

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# ---------------- SYSTEM STATUS ----------------

@app.get("/api/system")
def system_status():
    return {
        "system": "CyberSentinel",
        "module": "Network Anomaly Detection",
        "ml_engine": "Not configured",
        "database": "Connected",
        "status": "development"
    }


# ---------------- REGISTER ----------------

@app.post("/register", response_model=UserResponse)
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(models.User).filter(
        (models.User.username == user.username) |
        (models.User.email == user.email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username or email already registered"
        )

    new_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
        role="Analyst"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ---------------- LOGIN ----------------

@app.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(models.User).filter(
        models.User.username == form_data.username
    ).first()

    if not user or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )

    access_token = create_access_token(
        data={
            "sub": user.username,
            "role": user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# ---------------- PROFILE ----------------

@app.get("/api/profile", response_model=UserResponse)
def profile(
    current_user: models.User = Depends(get_current_user)
):
    return current_user


# ---------------- ADD NETWORK TRAFFIC ----------------

@app.post("/api/traffic", response_model=TrafficResponse)
def add_traffic(
    traffic: TrafficCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):

    new_traffic = models.NetworkTraffic(
        source_ip=traffic.source_ip,
        destination_ip=traffic.destination_ip,
        source_port=traffic.source_port,
        destination_port=traffic.destination_port,
        protocol=traffic.protocol,
        packet_size=traffic.packet_size,
        duration=traffic.duration,
        bytes_sent=traffic.bytes_sent,
        bytes_received=traffic.bytes_received
    )

    db.add(new_traffic)
    db.commit()
    db.refresh(new_traffic)

    return new_traffic

@app.get("/api/traffic", response_model=list[TrafficResponse])
def get_traffic(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    traffic_records = db.query(models.NetworkTraffic).all()

    return traffic_records
