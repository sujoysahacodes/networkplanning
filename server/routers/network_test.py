# Simple Network Map Test Router
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(prefix="/network-test", tags=["Network Test"])

@router.get("/simple-dashboard", response_class=HTMLResponse)
async def get_simple_dashboard():
    """Simple test dashboard"""
    
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SAL Network Test Dashboard</title>
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    </head>
    <body>
        <h1>SAL Brewing Company Network Test</h1>
        <div id="map" style="height: 500px;"></div>
        
        <script>
            // Initialize map
            const map = L.map('map').setView([39.8283, -98.5795], 4);
            
            // Add tile layer
            L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                attribution: '© OpenStreetMap contributors'
            }).addTo(map);
            
            // Add a test marker
            L.marker([39.8283, -98.5795]).addTo(map)
                .bindPopup('SAL Network Center')
                .openPopup();
        </script>
    </body>
    </html>
    """
    
    return HTMLResponse(content=html_content)