from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.core.security import verify_password, get_password_hash, create_access_token
from app.models.user import User
from app.models.organization import Organization
from app.schemas.auth import UserLogin, UserCreate, UserResponse, Token
from app.api.deps import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=Token)
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == login_data.email).first()
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Account is disabled")
        
    access_token = create_access_token(
        subject=user.id,
        role=user.role,
        organization_id=user.organization_id
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }

@router.post("/register", response_model=UserResponse)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user_in.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    # Find or create organization
    org = db.query(Organization).filter(Organization.name == user_in.organization_name).first()
    if not org:
        org = Organization(name=user_in.organization_name or "Apex Cyber SME Solutions")
        db.add(org)
        db.flush()
        
    # PUBLIC REGISTRATION SAFETY RULE: Always force role to EMPLOYEE
    user = User(
        organization_id=org.id,
        email=user_in.email,
        hashed_password=get_password_hash(user_in.password),
        full_name=user_in.full_name,
        role="EMPLOYEE",
        department=user_in.department
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user

@router.post("/demo-login/{role}", response_model=Token)
def demo_quick_login(role: str, db: Session = Depends(get_db)):
    role_map = {
        "admin": "nithin@demo.local",
        "nithin": "nithin@demo.local",
        "analyst": "dhakshatha@demo.local",
        "dhakshatha": "dhakshatha@demo.local",
        "employee": "beneta@demo.local",
        "beneta": "beneta@demo.local",
        "super_admin": "superadmin@demo.local"
    }
    target_email = role_map.get(role.lower())
    if not target_email:
        raise HTTPException(status_code=400, detail="Invalid demo role requested")
        
    user = db.query(User).filter(User.email == target_email).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"Demo user {target_email} not found. Please run seed_data.py.")
        
    access_token = create_access_token(
        subject=user.id,
        role=user.role,
        organization_id=user.organization_id
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }
