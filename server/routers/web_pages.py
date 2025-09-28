from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime
from typing import Dict, List
import random
import os
from pathlib import Path

from ..data.breweries import BREWERIES
from ..data.distribution_centers import DISTRIBUTION_CENTERS
from ..data.wholesalers import WHOLESALERS

router = APIRouter(tags=["Web Pages"])

# Get the absolute path to templates directory
current_dir = Path(__file__).parent.parent
templates_dir = current_dir / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Main dashboard page"""
    
    # Calculate network statistics
    network_stats = {
        "breweries": len(BREWERIES),
        "distribution_centers": len(DISTRIBUTION_CENTERS),
        "wholesalers": len(WHOLESALERS),
        "routes": len(BREWERIES) * 3 + len(DISTRIBUTION_CENTERS) * 8  # Approximate route count
    }
    
    # Generate sample recent activity
    recent_activity = []
    
    # Add some breweries
    for brewery in BREWERIES[:3]:
        recent_activity.append({
            "name": brewery["name"],
            "type": "brewery",
            "location": f"{brewery['city']}, {brewery['state']}",
            "utilization": random.randint(75, 95)
        })
    
    # Add some DCs
    for dc in DISTRIBUTION_CENTERS[:4]:
        recent_activity.append({
            "name": dc["dc_name"],
            "type": "dc", 
            "location": f"{dc['location']['city']}, {dc['location']['state']}",
            "utilization": random.randint(60, 90)
        })
    
    # Add some wholesalers
    for wholesaler in WHOLESALERS[:3]:
        recent_activity.append({
            "name": wholesaler["name"],
            "type": "wholesaler",
            "location": f"{wholesaler['location']['city']}, {wholesaler['location']['state']}",
            "utilization": random.randint(40, 80)
        })
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "network_stats": network_stats,
        "recent_activity": recent_activity,
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Redirect to main dashboard"""
    return await home(request)

@router.get("/network-map", response_class=HTMLResponse)
async def network_map_page(request: Request):
    """Network map page - redirect to existing map endpoint"""
    return HTMLResponse(content='''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Redirecting to Network Map...</title>
        <meta http-equiv="refresh" content="0; url=/api/network-map/interactive-dashboard">
    </head>
    <body>
        <p>Redirecting to network map...</p>
        <script>
            window.location.href = '/api/network-map/interactive-dashboard';
        </script>
    </body>
    </html>
    ''')

@router.get("/operations", response_class=HTMLResponse)
async def operations_page(request: Request):
    """Operations overview page"""
    return templates.TemplateResponse("operations.html", {
        "request": request,
        "breweries": BREWERIES,
        "distribution_centers": DISTRIBUTION_CENTERS[:10],  # Show first 10
        "wholesalers": WHOLESALERS[:15]  # Show first 15
    })

@router.get("/analytics", response_class=HTMLResponse)
async def analytics_page(request: Request):
    """Analytics and reporting page"""
    return templates.TemplateResponse("analytics.html", {
        "request": request
    })

@router.get("/reports", response_class=HTMLResponse)
async def reports_page(request: Request):
    """Reports and documentation page"""
    return templates.TemplateResponse("reports.html", {
        "request": request
    })