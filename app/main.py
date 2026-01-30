from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api import deps
from app import models, crud
from app.db.session import SessionLocal
from app.schemas.user import UserCreate
from app.routers import auth, product, shopping, order, payment

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set all CORS enabled origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(product.router, prefix=f"{settings.API_V1_STR}/products", tags=["products"])
app.include_router(shopping.router, prefix=f"{settings.API_V1_STR}", tags=["shopping"]) # /cart and /favorites
app.include_router(order.router, prefix=f"{settings.API_V1_STR}", tags=["orders"]) # /orders
app.include_router(payment.router, prefix=f"{settings.API_V1_STR}", tags=["payments"])

@app.on_event("startup")
def startup_db_client():
    # Create Tables (for SQLite mainly, Alembic should be used in prod)
    # models.Base.metadata.create_all(bind=engine) 
    # Better to use Alembic, but for quick local run without migrations:
    from app.db.session import engine
    from app.db.base_class import Base
    Base.metadata.create_all(bind=engine)

    # Seed Superadmin
    db = SessionLocal()
    try:
        user = crud.user.get_by_phone(db, phone=settings.SUPERADMIN_PHONE)
        if not user:
            user_in = UserCreate(
                phone=settings.SUPERADMIN_PHONE,
                password=settings.SUPERADMIN_PASSWORD,
                is_superadmin=True,
                full_name="Super Admin"
            )
            crud.user.create(db, obj_in=user_in)
            print("Superadmin created")
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Welcome to Ecowd API"}
