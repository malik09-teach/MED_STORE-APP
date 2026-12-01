from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean, Float, select
from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class ProductModel(Base):
    __tablename__ = "products"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String, index=True)
    category: Mapped[str] = mapped_column(String)  # 'medicine' | 'general'
    price: Mapped[int] = mapped_column(Integer)
    online_mrp: Mapped[int] = mapped_column(Integer)
    trade_cost: Mapped[int] = mapped_column(Integer)
    stock: Mapped[int] = mapped_column(Integer)
    batch: Mapped[str] = mapped_column(String)
    rack: Mapped[str] = mapped_column(String)
    expiry_days: Mapped[int] = mapped_column(Integer)
    salt: Mapped[str | None] = mapped_column(String, nullable=True)
    requires_rx: Mapped[bool] = mapped_column(Boolean, default=False)
    unit: Mapped[str] = mapped_column(String)


class ExpenseModel(Base):
    __tablename__ = "expenses"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String)
    category: Mapped[str] = mapped_column(String)
    amount: Mapped[int] = mapped_column(Integer)
    period: Mapped[str] = mapped_column(String)  # 'day' | 'month'
    date_label: Mapped[str] = mapped_column(String)


class SalesLedgerModel(Base):
    __tablename__ = "sales_ledger"

    period: Mapped[str] = mapped_column(String, primary_key=True)  # 'day' | 'month'
    rx_sales: Mapped[int] = mapped_column(Integer)
    gen_sales: Mapped[int] = mapped_column(Integer)
    orders: Mapped[int] = mapped_column(Integer)
    gross_margin_rate: Mapped[float] = mapped_column(Float, default=0.25)


SEED_PRODUCTS = [
    ProductModel(id="med-1", name="Augmentin 625mg Tabs", category="medicine", price=490, online_mrp=515, trade_cost=410, stock=0, batch="BATCH-AUG09", rack="A-12", expiry_days=195, salt="Amoxicillin 500mg + Clavulanic Acid 125mg", requires_rx=True, unit="10 Tabs Pack"),
    ProductModel(id="med-2", name="Amoxil-Clav 625mg (Salt Alt)", category="medicine", price=385, online_mrp=395, trade_cost=305, stock=24, batch="BATCH-AMX41", rack="A-14", expiry_days=240, salt="Amoxicillin 500mg + Clavulanic Acid 125mg", requires_rx=True, unit="10 Tabs Pack"),
    ProductModel(id="med-3", name="Panadol Extra 500mg", category="medicine", price=45, online_mrp=48, trade_cost=36, stock=85, batch="BATCH-PAN88", rack="B-02", expiry_days=310, salt="Paracetamol 500mg + Caffeine 65mg", requires_rx=False, unit="10 Tabs Strip"),
    ProductModel(id="med-4", name="Risek 40mg Capsules", category="medicine", price=340, online_mrp=355, trade_cost=272, stock=30, batch="BATCH-RSK19", rack="A-04", expiry_days=145, salt="Omeprazole 40mg (PPI)", requires_rx=True, unit="14 Caps Pack"),
    ProductModel(id="med-5", name="Septran DS Tablets", category="medicine", price=120, online_mrp=128, trade_cost=94, stock=18, batch="BATCH-SEP04", rack="C-07", expiry_days=8, salt="Sulfamethoxazole + Trimethoprim", requires_rx=True, unit="10 Tabs Strip"),
    ProductModel(id="med-6", name="Brufen 400mg Tablets", category="medicine", price=60, online_mrp=65, trade_cost=46, stock=42, batch="BATCH-BRF22", rack="B-05", expiry_days=14, salt="Ibuprofen 400mg (NSAID)", requires_rx=False, unit="10 Tabs Strip"),
    ProductModel(id="med-7", name="Gaviscon Liquid Advance", category="medicine", price=295, online_mrp=310, trade_cost=235, stock=12, batch="BATCH-GAV11", rack="D-01", expiry_days=23, salt="Sodium Alginate + Potassium Bicarbonate", requires_rx=False, unit="120ml Bottle"),
    ProductModel(id="med-8", name="Disprin 300mg Soluble", category="medicine", price=35, online_mrp=38, trade_cost=27, stock=70, batch="BATCH-DSP60", rack="B-01", expiry_days=280, salt="Acetylsalicylic Acid 300mg (Aspirin)", requires_rx=False, unit="10 Tabs Strip"),
    ProductModel(id="gen-1", name="Kolson Penne Pasta 400g", category="general", price=260, online_mrp=275, trade_cost=215, stock=28, batch="MART-G10", rack="G-03", expiry_days=180, salt=None, requires_rx=False, unit="400g Pack"),
    ProductModel(id="gen-2", name="Olpers Full Cream Milk 1L", category="general", price=290, online_mrp=300, trade_cost=252, stock=16, batch="MART-M02", rack="G-01", expiry_days=26, salt=None, requires_rx=False, unit="1 Liter Carton"),
]


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        existing = (await session.execute(select(ProductModel))).scalars().first()
        if not existing:
            session.add_all(SEED_PRODUCTS)
            session.add_all([
                ExpenseModel(id="exp-1", title="Generator Diesel & Backup Fuel", category="Utilities & Fuel", amount=1100, period="day", date_label="Today, 08:30 AM"),
                ExpenseModel(id="exp-2", title="Distributor Cold-Chain Van Freight", category="Distributor Freight", amount=650, period="day", date_label="Today, 09:00 AM"),
                ExpenseModel(id="exp-3", title="Pharmacy Staff Monthly Salaries", category="Staff Salary", amount=68000, period="month", date_label="This Month"),
                ExpenseModel(id="exp-4", title="Commercial Shop Rent (F-10)", category="Shop Rent & Tax", amount=45000, period="month", date_label="This Month"),
                ExpenseModel(id="exp-5", title="IESCO Commercial Electricity Bill", category="Utilities & Fuel", amount=18500, period="month", date_label="This Month"),
            ])
            session.add_all([
                SalesLedgerModel(period="day", rx_sales=14850, gen_sales=6950, orders=34, gross_margin_rate=0.25),
                SalesLedgerModel(period="month", rx_sales=412000, gen_sales=198500, orders=940, gross_margin_rate=0.25),
            ])
            await session.commit()


async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session