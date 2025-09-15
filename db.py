import os
from datetime import datetime, date, timedelta
from sqlalchemy import create_engine, Column, Integer, String, DateTime, JSON, Text
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH", "cti.db")
engine = create_engine(f"sqlite:///{DB_PATH}", echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, future=True)
Base = declarative_base()

class Ioc(Base):
    __tablename__ = "iocs"
    id = Column(Integer, primary_key=True)
    type = Column(String(20), index=True)      # ip, domain, url, hash
    value = Column(Text, index=True)
    score = Column(Integer, default=0, index=True)
    tags = Column(Text, default="")            # comma-separated
    sources = Column(Text, default="")         # comma-separated
    details = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

def init_db():
    Base.metadata.create_all(engine)

def insert_lookup(doc: dict):
    with SessionLocal() as s:
        i = Ioc(
            type=doc.get("type"),
            value=doc.get("value"),
            score=int(doc.get("score") or 0),
            tags=",".join(doc.get("tags", [])),
            sources=",".join(doc.get("sources", [])),
            details=doc.get("details"),
            created_at=doc.get("created_at") or datetime.utcnow(),
        )
        s.add(i)
        s.commit()
        s.refresh(i)
        return i.id

def recent_lookups(limit=200):
    with SessionLocal() as s:
        rows = s.query(Ioc).order_by(Ioc.created_at.desc()).limit(limit).all()
        return rows

def tag_ioc(ioc_id: int, tag: str):
    with SessionLocal() as s:
        i = s.get(Ioc, ioc_id)
        if not i:
            return
        tags = [t for t in (i.tags.split(",") if i.tags else []) if t]
        if tag not in tags:
            tags.append(tag)
        i.tags = ",".join(tags)
        s.add(i)
        s.commit()

def summarize_stats():
    with SessionLocal() as s:
        total = s.query(Ioc).count()
        # by type
        by_type = {}
        for t in ["ip","domain","url","hash"]:
            by_type[t] = s.query(Ioc).filter(Ioc.type==t).count()

        # last 14 days trend
        today = date.today()
        start = today - timedelta(days=13)
        daily_points = []
        for i in range(14):
            d = start + timedelta(days=i)
            start_dt = datetime(d.year, d.month, d.day, 0, 0, 0)
            end_dt = datetime(d.year, d.month, d.day, 23, 59, 59)
            c = s.query(Ioc).filter(Ioc.created_at.between(start_dt, end_dt)).count()
            daily_points.append({"date": d.strftime("%Y-%m-%d"), "count": c})

        # top sources
        from collections import Counter
        src_counter = Counter()
        for row in s.query(Ioc.sources).all():
            if not row[0]:
                continue
            for src in row[0].split(","):
                if src:
                    src_counter[src] += 1
        top_sources = dict(src_counter.most_common(10))

        return {"total": total, "by_type": by_type, "daily": daily_points, "top_sources": top_sources}
