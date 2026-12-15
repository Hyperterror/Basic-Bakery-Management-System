#what modules are imported in the file auth.pyimport os i am building app on stramlit according to it
import jwt
from datetime import datetime, timedelta
import streamlit as st
import bcrypt
from typing import Optional
from pydantic import BaseModel, EmailStr, ValidationError
from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt as jose_jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from models import User  # Assuming you have a User model defined in models.py
from database import get_db  # Assuming you have a database.py for DB connection
from config import settings  # Assuming you have a config.py for configuration settings
from logger import logger  # Assuming you have a logger.py for logging
from email_utils import send_reset_email  # Assuming you have email utilities in email_utils.py
from itsdangerous import URLSafeTimedSerializer, SignatureExpired, BadSignature
from fastapi import Depends
from fastapi.responses import JSONResponse
from fastapi.requests import Request

          