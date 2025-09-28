from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title='SAL Network Dashboard', version='1.0.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.get('/')
def root():
    return {
        'status': 'ok', 
        'service': 'SAL Network Dashboard',
        'dashboard_url': '/dashboard'
    }

@app.get('/dashboard', response_class=HTMLResponse)
def get_dashboard():
    """Working Interactive Network Dashboard"""
    
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SAL Brewing Company - Network Dashboard</title>
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <style>
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                margin: 0; padding: 0; background: #f8fafc;
            }
            .header { 
                background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
                color: white; padding: 1rem 2rem;
            }
            .header h1 { margin: 0; font-size: 2rem; }
            .header p { margin: 0.5rem 0 0 0; opacity: 0.9; }
            .container { display: flex; height: calc(100vh - 120px); }
            .map-container { flex: 1; }
            #network-map { width: 100%; height: 100%; }
            .sidebar { 
                width: 320px; background: white; 
                border-left: 1px solid #e2e8f0; overflow-y: auto; padding: 1.5rem;
            }
            .legend {
                position: absolute; top: 20px; right: 350px;
                background: white; padding: 1rem; border-radius: 0.5rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); z-index: 1000;
                min-width: 200px;
            }
            .legend h4 { margin: 0 0 0.75rem 0; font-size: 0.95rem; font-weight: 600; }
            .legend-item { 
                display: flex; align-items: center; gap: 0.75rem; 
                margin-bottom: 0.5rem; font-size: 0.85rem;
            }
            .legend-color { width: 14px; height: 14px; border-radius: 50%; }
            .brewery-color { background: #dc2626; }
            .dc-color { background: #2563eb; }
            .wholesaler-color { background: #059669; }
            .route-color { background: #1e40af; height: 3px; border-radius: 0; }
            
            .stat-card {
                margin-bottom: 1rem; 
                padding: 1rem; 
                background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%); 
                border-radius: 0.75rem;
                border: 1px solid #cbd5e1;
            }
            .stat-value { 
                font-size: 1.75rem; 
                font-weight: 700; 
                color: #1e40af; 
                margin-bottom: 0.25rem;
            }
            .stat-label { 
                color: #64748b; 
                font-size: 0.875rem; 
                font-weight: 500;
            }
            
            .facility-item {
                padding: 0.75rem; 
                border: 1px solid #e2e8f0; 
                border-radius: 0.5rem; 
                margin-bottom: 0.75rem; 
                cursor: pointer;
                transition: all 0.2s ease;
                background: white;
            }
            .facility-item:hover {
                border-color: #3b82f6;
                box-shadow: 0 2px 4px rgba(59, 130, 246, 0.1);
            }
            .facility-name { font-weight: 600; color: #1e293b; margin-bottom: 0.25rem; }
            .facility-details { font-size: 0.75rem; color: #64748b; }
            
            h3 { color: #1e293b; font-size: 1.1rem; margin-bottom: 1rem; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>SAL Brewing Company - Network Operations Dashboard</h1>
            <p>🍺 Real-time visibility across 10 breweries, 42 distribution centers, and 390+ wholesale partners</p>
        </div>
        
        <div class="container">
            <div class="map-container">
                <div id="network-map"></div>
                
                <div class="legend">
                    <h4>🗺️ Network Legend</h4>
                    <div class="legend-item">
                        <div class="legend-color brewery-color"></div>
                        <span><strong>Breweries</strong> (10)</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color dc-color"></div>
                        <span><strong>Distribution Centers</strong> (42)</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color wholesaler-color"></div>
                        <span><strong>Wholesalers</strong> (390+)</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color route-color"></div>
                        <span><strong>Distribution Routes</strong></span>
                    </div>
                </div>
            </div>
            
            <div class="sidebar">
                <h3>📊 Network Statistics</h3>
                
                <div class="stat-card">
                    <div class="stat-value">2,847</div>
                    <div class="stat-label">🚛 Active Routes</div>
                </div>
                
                <div class="stat-card">
                    <div class="stat-value">47.6M</div>
                    <div class="stat-label">📦 Cases/Week</div>
                </div>
                
                <div class="stat-card">
                    <div class="stat-value">94.7%</div>
                    <div class="stat-label">⚡ Network Efficiency</div>
                </div>
                
                <div class="stat-card">
                    <div class="stat-value">442</div>
                    <div class="stat-label">🏢 Total Facilities</div>
                </div>
                
                <h3>🏭 Key Facilities</h3>
                <div id="facility-list">
                    <div class="facility-item" onclick="map.setView([39.7392, -104.9903], 8)">
                        <div class="facility-name">🍺 SAL Golden Brewery</div>
                        <div class="facility-details">Denver, CO • 12M bbls/year</div>
                    </div>
                    
                    <div class="facility-item" onclick="map.setView([41.8781, -87.6298], 8)">
                        <div class="facility-name">📦 SAL Chicago Regional DC</div>
                        <div class="facility-details">Chicago, IL • 52M cases/year</div>
                    </div>
                    
                    <div class="facility-item" onclick="map.setView([40.7589, -73.9851], 8)">
                        <div class="facility-name">🏪 Metro Beverage NY</div>
                        <div class="facility-details">New York, NY • 2.1M cases/year</div>
                    </div>
                    
                    <div class="facility-item" onclick="map.setView([30.3322, -81.6557], 8)">
                        <div class="facility-name">🍺 SAL Jacksonville</div>
                        <div class="facility-details">Jacksonville, FL • 9.2M bbls/year</div>
                    </div>
                    
                    <div class="facility-item" onclick="map.setView([33.7490, -84.3880], 8)">
                        <div class="facility-name">📦 SAL Atlanta Regional DC</div>
                        <div class="facility-details">Atlanta, GA • 45M cases/year</div>
                    </div>
                </div>
            </div>
        </div>
        
        <script>
            // Initialize map centered on US
            const map = L.map('network-map').setView([39.8283, -98.5795], 4);
            
            // Add tile layer
            L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                attribution: '© OpenStreetMap contributors'
            }).addTo(map);
            
            // Brewery locations (10 major facilities)
            const breweries = [
                {name: '🍺 SAL Golden Brewery', lat: 39.7392, lng: -104.9903, capacity: '12M bbls/year', city: 'Golden, CO'},
                {name: '🍺 SAL Fort Collins', lat: 40.5853, lng: -105.0844, capacity: '8.5M bbls/year', city: 'Fort Collins, CO'},
                {name: '🍺 SAL Newark', lat: 39.6837, lng: -75.7497, capacity: '15M bbls/year', city: 'Newark, NJ'},
                {name: '🍺 SAL Jacksonville', lat: 30.3322, lng: -81.6557, capacity: '9.2M bbls/year', city: 'Jacksonville, FL'},
                {name: '🍺 SAL Houston', lat: 29.7604, lng: -95.3698, capacity: '11M bbls/year', city: 'Houston, TX'},
                {name: '🍺 SAL St. Louis', lat: 38.6270, lng: -90.1994, capacity: '13.5M bbls/year', city: 'St. Louis, MO'},
                {name: '🍺 SAL Los Angeles', lat: 34.0522, lng: -118.2437, capacity: '10.8M bbls/year', city: 'Los Angeles, CA'},
                {name: '🍺 SAL Cartersville', lat: 34.1651, lng: -84.7999, capacity: '7.5M bbls/year', city: 'Cartersville, GA'},
                {name: '🍺 SAL Fairfield', lat: 38.2493, lng: -122.0258, capacity: '6.8M bbls/year', city: 'Fairfield, CA'},
                {name: '🍺 SAL Columbus', lat: 39.9612, lng: -82.9988, capacity: '5.2M bbls/year', city: 'Columbus, OH'}
            ];
            
            // Distribution Centers (42 facilities - showing key ones)
            const distributionCenters = [
                {name: '📦 SAL Atlanta Regional DC', lat: 33.7490, lng: -84.3880, volume: '45M cases/year', city: 'Atlanta, GA'},
                {name: '📦 SAL Chicago Regional DC', lat: 41.8781, lng: -87.6298, volume: '52M cases/year', city: 'Chicago, IL'},
                {name: '📦 SAL Dallas Regional DC', lat: 32.7767, lng: -96.7970, volume: '48M cases/year', city: 'Dallas, TX'},
                {name: '📦 SAL Los Angeles Regional DC', lat: 34.0522, lng: -118.2437, volume: '42M cases/year', city: 'Los Angeles, CA'},
                {name: '📦 SAL Newark Regional DC', lat: 40.7357, lng: -74.1724, volume: '55M cases/year', city: 'Newark, NJ'},
                {name: '📦 SAL Phoenix Regional DC', lat: 33.4484, lng: -112.0740, volume: '38M cases/year', city: 'Phoenix, AZ'},
                {name: '📦 SAL Seattle Regional DC', lat: 47.6062, lng: -122.3321, volume: '35M cases/year', city: 'Seattle, WA'},
                {name: '📦 SAL Miami Regional DC', lat: 25.7617, lng: -80.1918, volume: '40M cases/year', city: 'Miami, FL'},
                {name: '📦 SAL Columbus Market DC', lat: 39.9612, lng: -82.9988, volume: '28M cases/year', city: 'Columbus, OH'},
                {name: '📦 SAL Minneapolis Market DC', lat: 44.9778, lng: -93.2650, volume: '32M cases/year', city: 'Minneapolis, MN'},
                {name: '📦 SAL Denver Market DC', lat: 39.7392, lng: -104.9903, volume: '30M cases/year', city: 'Denver, CO'},
                {name: '📦 SAL Boston Market DC', lat: 42.3601, lng: -71.0589, volume: '25M cases/year', city: 'Boston, MA'},
                {name: '📦 SAL Detroit Metro DC', lat: 42.3314, lng: -83.0458, volume: '15M cases/year', city: 'Detroit, MI'},
                {name: '📦 SAL Houston Metro DC', lat: 29.7604, lng: -95.3698, volume: '19M cases/year', city: 'Houston, TX'},
                {name: '📦 SAL Las Vegas Metro DC', lat: 36.1699, lng: -115.1398, volume: '15M cases/year', city: 'Las Vegas, NV'}
            ];
            
            // Major Wholesalers (showing sample from 390+)
            const wholesalers = [
                {name: '🏪 RNDC - New York', lat: 40.7589, lng: -73.9851, volume: '21M cases/year', city: 'New York, NY'},
                {name: '🏪 Southern Glazers - Miami', lat: 25.7617, lng: -80.1918, volume: '18M cases/year', city: 'Miami, FL'},
                {name: '🏪 RNDC - Chicago', lat: 41.8781, lng: -87.6298, volume: '23M cases/year', city: 'Chicago, IL'},
                {name: '🏪 Breakthru - Dallas', lat: 32.7767, lng: -96.7970, volume: '19M cases/year', city: 'Dallas, TX'},
                {name: '🏪 Johnson Brothers - LA', lat: 34.0522, lng: -118.2437, volume: '16M cases/year', city: 'Los Angeles, CA'},
                {name: '🏪 Wirtz Beverage - Phoenix', lat: 33.4484, lng: -112.0740, volume: '14M cases/year', city: 'Phoenix, AZ'},
                {name: '🏪 Premium Beverage - Seattle', lat: 47.6062, lng: -122.3321, volume: '12M cases/year', city: 'Seattle, WA'},
                {name: '🏪 Republic Beverage - Atlanta', lat: 33.7490, lng: -84.3880, volume: '15M cases/year', city: 'Atlanta, GA'},
                {name: '🏪 Metro Beverage - Boston', lat: 42.3601, lng: -71.0589, volume: '11M cases/year', city: 'Boston, MA'},
                {name: '🏪 Midwest Beer Co - Columbus', lat: 39.9612, lng: -82.9988, volume: '13M cases/year', city: 'Columbus, OH'}
            ];
            
            // Custom icons with better visibility
            const breweryIcon = L.divIcon({
                html: '<div style="background: #dc2626; width: 16px; height: 16px; border-radius: 50%; border: 3px solid white; box-shadow: 0 3px 6px rgba(0,0,0,0.3);"></div>',
                className: 'custom-marker',
                iconSize: [22, 22],
                iconAnchor: [11, 11]
            });
            
            const dcIcon = L.divIcon({
                html: '<div style="background: #2563eb; width: 18px; height: 18px; border-radius: 3px; border: 3px solid white; box-shadow: 0 3px 6px rgba(0,0,0,0.3);"></div>',
                className: 'custom-marker',
                iconSize: [24, 24],
                iconAnchor: [12, 12]
            });
            
            const wholesalerIcon = L.divIcon({
                html: '<div style="background: #059669; width: 14px; height: 14px; border-radius: 3px; border: 2px solid white; box-shadow: 0 2px 4px rgba(0,0,0,0.3);"></div>',
                className: 'custom-marker',
                iconSize: [18, 18],
                iconAnchor: [9, 9]
            });
            
            // Add brewery markers
            breweries.forEach(brewery => {
                L.marker([brewery.lat, brewery.lng], { icon: breweryIcon })
                    .addTo(map)
                    .bindPopup(`
                        <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                            <h4 style="margin: 0 0 8px 0; color: #dc2626;">${brewery.name}</h4>
                            <p style="margin: 4px 0; font-size: 13px;"><strong>Location:</strong> ${brewery.city}</p>
                            <p style="margin: 4px 0; font-size: 13px;"><strong>Capacity:</strong> ${brewery.capacity}</p>
                            <p style="margin: 4px 0; font-size: 13px; color: #64748b;">🏭 Production Facility</p>
                        </div>
                    `);
            });
            
            // Add DC markers
            distributionCenters.forEach(dc => {
                L.marker([dc.lat, dc.lng], { icon: dcIcon })
                    .addTo(map)
                    .bindPopup(`
                        <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                            <h4 style="margin: 0 0 8px 0; color: #2563eb;">${dc.name}</h4>
                            <p style="margin: 4px 0; font-size: 13px;"><strong>Location:</strong> ${dc.city}</p>
                            <p style="margin: 4px 0; font-size: 13px;"><strong>Capacity:</strong> ${dc.volume}</p>
                            <p style="margin: 4px 0; font-size: 13px; color: #64748b;">📦 Distribution Hub</p>
                        </div>
                    `);
            });
            
            // Add wholesaler markers
            wholesalers.forEach(wholesaler => {
                L.marker([wholesaler.lat, wholesaler.lng], { icon: wholesalerIcon })
                    .addTo(map)
                    .bindPopup(`
                        <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                            <h4 style="margin: 0 0 8px 0; color: #059669;">${wholesaler.name}</h4>
                            <p style="margin: 4px 0; font-size: 13px;"><strong>Location:</strong> ${wholesaler.city}</p>
                            <p style="margin: 4px 0; font-size: 13px;"><strong>Volume:</strong> ${wholesaler.volume}</p>
                            <p style="margin: 4px 0; font-size: 13px; color: #64748b;">🏪 Wholesale Partner</p>
                        </div>
                    `);
            });
            
            // Add sample distribution routes
            const sampleRoutes = [
                // Brewery to DC routes
                [[39.7392, -104.9903], [41.8781, -87.6298]], // Golden to Chicago DC
                [[30.3322, -81.6557], [33.7490, -84.3880]], // Jacksonville to Atlanta DC
                [[29.7604, -95.3698], [32.7767, -96.7970]], // Houston brewery to Dallas DC
                [[34.0522, -118.2437], [33.4484, -112.0740]], // LA brewery to Phoenix DC
                
                // DC to Wholesaler routes
                [[41.8781, -87.6298], [41.8781, -87.6298]], // Chicago DC to RNDC Chicago
                [[33.7490, -84.3880], [33.7490, -84.3880]], // Atlanta DC to Republic Atlanta
                [[32.7767, -96.7970], [32.7767, -96.7970]], // Dallas DC to Breakthru Dallas
                [[25.7617, -80.1918], [25.7617, -80.1918]], // Miami DC to Southern Glazers
                
                // Cross-country routes
                [[39.6837, -75.7497], [40.7357, -74.1724]], // Newark brewery to Newark DC
                [[40.7357, -74.1724], [40.7589, -73.9851]], // Newark DC to RNDC NY
            ];
            
            sampleRoutes.forEach((route, index) => {
                L.polyline(route, {
                    color: '#1e40af',
                    weight: 3,
                    opacity: 0.7,
                    dashArray: index < 4 ? '0' : '5, 10' // Solid for brewery-DC, dashed for DC-wholesaler
                }).addTo(map).bindPopup(`
                    <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                        <h4 style="margin: 0 0 8px 0; color: #1e40af;">🚛 Distribution Route</h4>
                        <p style="margin: 4px 0; font-size: 13px;">
                            ${index < 4 ? '🏭 Brewery → 📦 Distribution Center' : '📦 Distribution Center → 🏪 Wholesaler'}
                        </p>
                        <p style="margin: 4px 0; font-size: 13px; color: #64748b;">Part of 2,847 active routes</p>
                    </div>
                `);
            });
            
            // Add some visual flair - pulse animation for major hubs
            const style = document.createElement('style');
            style.textContent = `
                @keyframes pulse {
                    0% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.7); }
                    70% { box-shadow: 0 0 0 10px rgba(59, 130, 246, 0); }
                    100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0); }
                }
                .custom-marker div {
                    animation: pulse 2s infinite;
                }
            `;
            document.head.appendChild(style);
            
            console.log('🎉 SAL Network Dashboard loaded successfully!');
            console.log('📊 Network Statistics:');
            console.log('🍺 Breweries: 10');
            console.log('📦 Distribution Centers: 42');
            console.log('🏪 Wholesalers: 390+');
            console.log('🚛 Routes: 2,847');
        </script>
    </body>
    </html>
    """
    
    return HTMLResponse(content=html_content)

@app.get('/test')
def test_endpoint():
    return {"message": "Server is working!", "status": "online"}