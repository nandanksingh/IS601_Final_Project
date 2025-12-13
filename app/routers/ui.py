# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment-14: UI Route Handlers
# File: app/routers/ui.py
# ----------------------------------------------------------
# Description:
# Defines routes for rendering HTML pages using Jinja2.
# Provides navigation endpoints for public and authenticated views.
# Serves templates for login, registration, dashboard, and logout.
# Keeps UI routing separate from API and business logic.
# Supports frontend driven authentication flow using stored tokens.
# ----------------------------------------------------------

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

# Router for UI page endpoints
router = APIRouter(tags=["UI Pages"])

# Jinja2 template loader
templates = Jinja2Templates(directory="templates")


# ----------------------------------------------------------
# Public Homepage
# ----------------------------------------------------------
@router.get("/", response_class=HTMLResponse)
def home_page(request: Request):
    """
    Renders the public landing page.
    """
    return templates.TemplateResponse("index.html", {"request": request})


# ----------------------------------------------------------
# Login Page
# ----------------------------------------------------------
@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    """
    Renders the user login page.
    """
    return templates.TemplateResponse("login.html", {"request": request})


# ----------------------------------------------------------
# Registration Page
# ----------------------------------------------------------
@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    """
    Renders the user registration page.
    """
    return templates.TemplateResponse("register.html", {"request": request})


# ----------------------------------------------------------
# Dashboard Page
# ----------------------------------------------------------
@router.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    """
    Renders the dashboard page.
    Frontend logic verifies authentication using stored tokens.
    """
    return templates.TemplateResponse("dashboard.html", {"request": request})


# ----------------------------------------------------------
# Logout Page
# ----------------------------------------------------------
@router.get("/logout", response_class=HTMLResponse)
def logout_page(request: Request):
    """
    Renders the logout page.
    Frontend clears authentication data and redirects the user.
    """
    return templates.TemplateResponse("logout.html", {"request": request})
