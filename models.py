from sqlalchemy import Column, Integer, String, Float
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="Analyst")


class NetworkTraffic(Base):
    __tablename__ = "network_traffic"

    id = Column(Integer, primary_key=True, index=True)

    source_ip = Column(String, nullable=False)
    destination_ip = Column(String, nullable=False)

    source_port = Column(Integer, nullable=False)
    destination_port = Column(Integer, nullable=False)

    protocol = Column(String, nullable=False)

    packet_size = Column(Float, nullable=False)
    duration = Column(Float, nullable=False)

    bytes_sent = Column(Float, nullable=False)
    bytes_received = Column(Float, nullable=False)
