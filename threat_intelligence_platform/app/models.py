from sqlalchemy import create_engine, Column, String, Integer, DateTime, Text, Boolean, Float, JSON
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()

class ThreatActor(Base):
    __tablename__ = 'threat_actors'
    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    alias = Column(String(255))
    category = Column(String(100))
    country = Column(String(100))
    activity_level = Column(String(50))
    last_seen = Column(DateTime)
    targets = Column(JSON)
    techniques = Column(JSON)
    risk_score = Column(Integer)
    description = Column(Text)
    infrastructure = Column(JSON)
    campaigns = Column(JSON)

class ThreatFinding(Base):
    __tablename__ = 'threat_findings'
    id = Column(Integer, primary_key=True)
    domain = Column(String(255))
    source = Column(String(255))
    finding_type = Column(String(100))
    content = Column(Text)
    confidence = Column(Integer)
    risk_level = Column(String(50))
    timestamp = Column(DateTime, default=datetime.now)
    threat_actor = Column(String(255))
    technical_details = Column(JSON)
    iocs = Column(JSON)
    ttps = Column(JSON)

class PreventiveAlert(Base):
    __tablename__ = 'preventive_alerts'
    id = Column(Integer, primary_key=True)
    alert_type = Column(String(100))
    severity = Column(String(50))
    description = Column(Text)
    indicators = Column(JSON)
    recommendation = Column(Text)
    timestamp = Column(DateTime, default=datetime.now)
    status = Column(String(50), default='active')
    technical_analysis = Column(JSON)
    mitigation_steps = Column(JSON)

# Configuración de base de datos
engine = create_engine('sqlite:///threat_intelligence.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
