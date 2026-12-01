# backend/app/agent/tools.py
import json
from langchain_core.tools import tool
from sqlalchemy import select
from app.infrastructure.database import AsyncSessionLocal, ProductModel


@tool
async def find_salt_substitute(medicine_name: str) -> str:
    """Find in-stock chemical salt equivalents when a prescribed medicine is out of stock."""
    async with AsyncSessionLocal() as session:
        products = (await session.execute(select(ProductModel))).scalars().all()
        target = next((p for p in products if medicine_name.lower() in p.name.lower()), None)
        if not target or not target.salt:
            return json.dumps({"found": False, "message": f"No salt match found for {medicine_name}."})

        substitutes = [
            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "stock": p.stock,
                "salt": p.salt,
                "requires_rx": p.requires_rx,
            }
            for p in products
            if p.salt == target.salt and p.id != target.id and p.stock > 0
        ]
        return json.dumps({
            "found": bool(substitutes),
            "requested": target.name,
            "requested_stock": target.stock,
            "salt": target.salt,
            "substitutes": substitutes,
        })


@tool
async def check_near_expiry_batches(max_days: int = 30) -> str:
    """Audit pharmacy and general store inventory for batches expiring within max_days (default 30 days)."""
    async with AsyncSessionLocal() as session:
        products = (await session.execute(select(ProductModel))).scalars().all()
        expiring = [
            {
                "id": p.id,
                "name": p.name,
                "batch": p.batch,
                "expiry_days": p.expiry_days,
                "stock": p.stock,
                "value_at_risk": p.price * p.stock,
            }
            for p in products
            if p.expiry_days <= max_days and p.stock > 0
        ]
        expiring.sort(key=lambda x: x["expiry_days"])
        return json.dumps({"count": len(expiring), "items": expiring})


@tool
async def search_dual_catalog(query: str) -> str:
    """Search both Pharmacy medicines and General Store items by name, salt, or symptom/use-case."""
    async with AsyncSessionLocal() as session:
        products = (await session.execute(select(ProductModel))).scalars().all()
        q = query.lower()
        matches = [
            {
                "id": p.id,
                "name": p.name,
                "category": p.category,
                "price": p.price,
                "online_mrp": p.online_mrp,
                "stock": p.stock,
                "salt": p.salt,
                "requires_rx": p.requires_rx,
            }
            for p in products
            if q in p.name.lower() or (p.salt and q in p.salt.lower()) or q in p.category.lower()
        ]
        return json.dumps({"matches": matches})