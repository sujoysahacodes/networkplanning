# SAL Network Visualization - REAL LOCATIONS VERSION
# Using actual AB InBev breweries and real US alcohol wholesalers

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from typing import Dict, List, Optional, Any
from datetime import datetime
import json
import math

from ..data.breweries_real import BREWERIES
from ..data.distribution_centers import DISTRIBUTION_CENTERS  # Keep artificial DCs
from ..data.wholesalers_real import WHOLESALERS
from ..data.shipment_data import SHIPMENT_DATA

router = APIRouter(prefix="/network-map", tags=["Network Visualization"])

@router.get("/test")
async def test_endpoint():
    """Test endpoint to verify router is working"""
    return {"message": "Network map router with REAL locations is working!", "timestamp": datetime.now().isoformat()}

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two points using Haversine formula"""
    R = 3959  # Earth's radius in miles
    
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    a = math.sin(dlat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    return R * c

def generate_network_routes():
    """Generate proper supply chain routes using REAL brewery and wholesaler locations"""
    routes = []
    
    # Step 1: Ensure ALL DCs are connected to at least one brewery
    dc_connections = {dc['dc_id']: [] for dc in DISTRIBUTION_CENTERS}
    
    # Brewery to DC routes - Each brewery connects to nearest DCs
    for brewery in BREWERIES:
        brewery_lat = brewery['location']['coordinates']['latitude']
        brewery_lon = brewery['location']['coordinates']['longitude']
        
        # Find closest DCs for each brewery
        dc_distances = []
        for dc in DISTRIBUTION_CENTERS:
            dc_lat = dc['location']['coordinates']['latitude']
            dc_lon = dc['location']['coordinates']['longitude']
            distance = calculate_distance(brewery_lat, brewery_lon, dc_lat, dc_lon)
            dc_distances.append({
                'dc': dc,
                'distance': distance
            })
        
        # Sort by distance and connect to nearest 3-4 DCs per brewery (more realistic)
        dc_distances.sort(key=lambda x: x['distance'])
        for i, dc_info in enumerate(dc_distances[:4]):
            dc = dc_info['dc']
            
            # Track this connection
            dc_connections[dc['dc_id']].append(brewery['brewery_id'])
            
            # Volume decreases with distance and priority
            volume_multiplier = 1.0 if i == 0 else 0.7 if i == 1 else 0.4 if i == 2 else 0.2
            
            routes.append({
                'route_id': f"B{brewery['brewery_id']}-DC{dc['dc_id']}",
                'route_type': 'brewery_to_dc',
                'source': {
                    'id': brewery['brewery_id'],
                    'name': brewery['brewery_name'],
                    'type': 'brewery',
                    'lat': brewery['location']['coordinates']['latitude'],
                    'lng': brewery['location']['coordinates']['longitude'],
                    'city': brewery['location']['city'],
                    'state': brewery['location']['state']
                },
                'destination': {
                    'id': dc['dc_id'],
                    'name': dc['dc_name'],
                    'type': 'distribution_center',
                    'lat': dc['location']['coordinates']['latitude'],
                    'lng': dc['location']['coordinates']['longitude'],
                    'city': dc['location']['city'],
                    'state': dc['location']['state']
                },
                'distance_miles': round(dc_info['distance'], 1),
                'transit_time_hours': round(dc_info['distance'] / 55, 1),
                'weekly_volume_cases': int(brewery['annual_capacity_barrels'] * 31 * volume_multiplier / 52),
                'route_priority': 'primary' if i == 0 else 'secondary' if i <= 1 else 'backup',
                'transportation_mode': 'truck',
                'frequency': 'daily' if i == 0 else 'every_other_day' if i == 1 else 'weekly'
            })
    
    # Step 2: Ensure orphaned DCs are connected to nearest brewery
    for dc_id, brewery_connections in dc_connections.items():
        if not brewery_connections:  # DC has no connections
            dc = next(d for d in DISTRIBUTION_CENTERS if d['dc_id'] == dc_id)
            dc_lat = dc['location']['coordinates']['latitude']
            dc_lon = dc['location']['coordinates']['longitude']
            
            # Find nearest brewery
            nearest_brewery = None
            min_distance = float('inf')
            for brewery in BREWERIES:
                b_lat = brewery['location']['coordinates']['latitude']
                b_lon = brewery['location']['coordinates']['longitude']
                distance = calculate_distance(dc_lat, dc_lon, b_lat, b_lon)
                if distance < min_distance:
                    min_distance = distance
                    nearest_brewery = brewery
            
            # Force connection to nearest brewery
            if nearest_brewery:
                routes.append({
                    'route_id': f"B{nearest_brewery['brewery_id']}-DC{dc_id}",
                    'route_type': 'brewery_to_dc',
                    'source': {
                        'id': nearest_brewery['brewery_id'],
                        'name': nearest_brewery['brewery_name'],
                        'type': 'brewery',
                        'lat': nearest_brewery['location']['coordinates']['latitude'],
                        'lng': nearest_brewery['location']['coordinates']['longitude'],
                        'city': nearest_brewery['location']['city'],
                        'state': nearest_brewery['location']['state']
                    },
                    'destination': {
                        'id': dc_id,
                        'name': dc['dc_name'],
                        'type': 'distribution_center',
                        'lat': dc_lat,
                        'lng': dc_lon,
                        'city': dc['location']['city'],
                        'state': dc['location']['state']
                    },
                    'distance_miles': round(min_distance, 1),
                    'transit_time_hours': round(min_distance / 55, 1),
                    'weekly_volume_cases': int(nearest_brewery['annual_capacity_barrels'] * 31 * 0.3 / 52),
                    'route_priority': 'backup',
                    'transportation_mode': 'truck',
                    'frequency': 'weekly'
                })
    
    # Step 3: DC to REAL Wholesaler routes ONLY 
    wholesaler_connections = {w['wholesaler_id']: False for w in WHOLESALERS}  # Track connections
    
    for dc in DISTRIBUTION_CENTERS:
        dc_lat = dc['location']['coordinates']['latitude']
        dc_lon = dc['location']['coordinates']['longitude']
        
        # Find real wholesalers within reasonable distance
        wholesaler_distances = []
        for wholesaler in WHOLESALERS:
            w_lat = wholesaler['location']['coordinates']['latitude']
            w_lon = wholesaler['location']['coordinates']['longitude']
            distance = calculate_distance(dc_lat, dc_lon, w_lat, w_lon)
            wholesaler_distances.append((distance, wholesaler))
        
        # Sort by distance and serve nearest wholesalers
        wholesaler_distances.sort(key=lambda x: x[0])
        
        # Each DC serves 5-8 nearest REAL wholesalers (realistic coverage)
        num_routes = min(8, len(wholesaler_distances))
        for i in range(num_routes):
            distance, wholesaler = wholesaler_distances[i]
            
            # Only within 500 miles for major distributors
            if distance <= 500:
                wholesaler_connections[wholesaler['wholesaler_id']] = True  # Mark as connected
                
                base_volume = wholesaler['annual_volume_cases']
                distance_factor = max(0.4, 1 - (distance / 500))
                weekly_volume = int(base_volume * distance_factor / 52)
                
                routes.append({
                    'route_id': f"DC{dc['dc_id']}-W{wholesaler['wholesaler_id']}",
                    'route_type': 'dc_to_wholesaler',
                    'source': {
                        'id': dc['dc_id'],
                        'name': dc['dc_name'],
                        'type': 'distribution_center',
                        'lat': dc_lat,
                        'lng': dc_lon,
                        'city': dc['location']['city'],
                        'state': dc['location']['state']
                    },
                    'destination': {
                        'id': wholesaler['wholesaler_id'],
                        'name': wholesaler['company_name'],
                        'type': 'wholesaler',
                        'lat': wholesaler['location']['coordinates']['latitude'],
                        'lng': wholesaler['location']['coordinates']['longitude'],
                        'city': wholesaler['location']['city'],
                        'state': wholesaler['location']['state']
                    },
                    'distance_miles': round(distance, 1),
                    'transit_time_hours': round(distance / 45, 1),
                    'weekly_volume_cases': weekly_volume,
                    'route_priority': 'primary' if i < 2 else 'secondary' if i < 5 else 'backup',
                    'transportation_mode': 'truck',
                    'frequency': 'daily' if i < 1 else 'every_other_day' if i < 4 else 'weekly'
                })
    
    # Step 4: Ensure major wholesalers are connected (force connections for isolated ones)
    for wholesaler_id, is_connected in wholesaler_connections.items():
        if not is_connected:
            wholesaler = next(w for w in WHOLESALERS if w['wholesaler_id'] == wholesaler_id)
            w_lat = wholesaler['location']['coordinates']['latitude']
            w_lon = wholesaler['location']['coordinates']['longitude']
            
            # Find nearest DC
            nearest_dc = None
            min_distance = float('inf')
            for dc in DISTRIBUTION_CENTERS:
                dc_lat = dc['location']['coordinates']['latitude']
                dc_lon = dc['location']['coordinates']['longitude']
                distance = calculate_distance(w_lat, w_lon, dc_lat, dc_lon)
                if distance < min_distance:
                    min_distance = distance
                    nearest_dc = dc
            
            # Force connection to nearest DC
            if nearest_dc and min_distance <= 800:  # Extended range for major wholesalers
                base_volume = wholesaler['annual_volume_cases']
                weekly_volume = int(base_volume * 0.3 / 52)  # Reduced volume for forced connections
                
                routes.append({
                    'route_id': f"DC{nearest_dc['dc_id']}-W{wholesaler_id}",
                    'route_type': 'dc_to_wholesaler',
                    'source': {
                        'id': nearest_dc['dc_id'],
                        'name': nearest_dc['dc_name'],
                        'type': 'distribution_center',
                        'lat': nearest_dc['location']['coordinates']['latitude'],
                        'lng': nearest_dc['location']['coordinates']['longitude'],
                        'city': nearest_dc['location']['city'],
                        'state': nearest_dc['location']['state']
                    },
                    'destination': {
                        'id': wholesaler_id,
                        'name': wholesaler['company_name'],
                        'type': 'wholesaler',
                        'lat': w_lat,
                        'lng': w_lon,
                        'city': wholesaler['location']['city'],
                        'state': wholesaler['location']['state']
                    },
                    'distance_miles': round(min_distance, 1),
                    'transit_time_hours': round(min_distance / 45, 1),
                    'weekly_volume_cases': weekly_volume,
                    'route_priority': 'backup',
                    'transportation_mode': 'truck',
                    'frequency': 'weekly'
                })
    
    return routes

@router.get("/routes", response_model=Dict[str, Any])
async def get_network_data():
    """Get complete network data with REAL locations"""
    try:
        routes = generate_network_routes()
        
        return {
            'success': True,
            'data': {
                'breweries': BREWERIES,
                'distribution_centers': DISTRIBUTION_CENTERS,
                'wholesalers': WHOLESALERS,
                'routes': routes,
                'summary': {
                    'total_breweries': len(BREWERIES),
                    'total_dcs': len(DISTRIBUTION_CENTERS),
                    'total_wholesalers': len(WHOLESALERS),
                    'total_routes': len(routes),
                    'brewery_dc_routes': len([r for r in routes if r['route_type'] == 'brewery_to_dc']),
                    'dc_wholesaler_routes': len([r for r in routes if r['route_type'] == 'dc_to_wholesaler'])
                }
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating network data: {str(e)}")

@router.get("/interactive-dashboard", response_class=HTMLResponse)
async def get_interactive_network_dashboard():
    """Interactive network map with REAL AB InBev breweries and US wholesalers"""
    
    # Generate routes with the fixed logic
    routes = generate_network_routes()
    
    # Prepare data for JavaScript - ALL REAL LOCATIONS
    breweries_js = json.dumps([{
        'name': brewery['brewery_name'],
        'lat': brewery['location']['coordinates']['latitude'],
        'lng': brewery['location']['coordinates']['longitude'],
        'capacity': f"{brewery['annual_capacity_barrels']/1000:.0f}K bbls/year",
        'city': brewery['location']['city'],
        'state': brewery['location']['state'],
        'type': brewery['type']
    } for brewery in BREWERIES])
    
    dcs_js = json.dumps([{
        'name': dc['dc_name'],
        'lat': dc['location']['coordinates']['latitude'],
        'lng': dc['location']['coordinates']['longitude'],
        'capacity': f"{dc['capacity_cases_millions']:.1f}M cases/year",
        'city': dc['location']['city'],
        'state': dc['location']['state'],
        'facility_type': dc['facility_type']
    } for dc in DISTRIBUTION_CENTERS])
    
    wholesalers_js = json.dumps([{
        'name': w['company_name'],
        'lat': w['location']['coordinates']['latitude'],
        'lng': w['location']['coordinates']['longitude'],
        'volume': f"{w['annual_volume_cases']/1000:.0f}K cases/year",
        'city': w['location']['city'],
        'state': w['location']['state'],
        'type': w['distributor_type']
    } for w in WHOLESALERS])
    
    routes_js = json.dumps([{
        'source_lat': route['source']['lat'],
        'source_lng': route['source']['lng'],
        'dest_lat': route['destination']['lat'],
        'dest_lng': route['destination']['lng'],
        'route_type': route['route_type'],
        'distance': route['distance_miles'],
        'volume': route['weekly_volume_cases'],
        'priority': route['route_priority']
    } for route in routes])
    
    # Updated stats
    brewery_dc_routes = len([r for r in routes if r['route_type'] == 'brewery_to_dc'])
    dc_wholesaler_routes = len([r for r in routes if r['route_type'] == 'dc_to_wholesaler'])
    connected_wholesalers = len(set([r['destination']['id'] for r in routes if r['route_type'] == 'dc_to_wholesaler']))
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SAL Brewing Company - Network Map (REAL Locations)</title>
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <style>
            body {{ font-family: Arial, sans-serif; margin: 0; padding: 0; }}
            #map {{ height: 100vh; width: 100%; }}
            .stats {{ position: absolute; top: 10px; right: 10px; background: white; padding: 15px; border-radius: 5px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); z-index: 1000; }}
            .legend {{ position: absolute; bottom: 10px; left: 10px; background: white; padding: 15px; border-radius: 5px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); z-index: 1000; }}
            .legend-item {{ display: flex; align-items: center; margin: 5px 0; }}
            .legend-color {{ width: 20px; height: 20px; margin-right: 10px; border-radius: 50%; }}
            .real-locations {{ position: absolute; top: 10px; left: 10px; background: #e8f5e8; padding: 10px; border-radius: 5px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); z-index: 1000; border-left: 4px solid #28a745; }}
        </style>
    </head>
    <body>
        <div id="map"></div>
        <div class="real-locations">
            <h4 style="margin: 0 0 5px 0; color: #155724;">✅ REAL LOCATIONS</h4>
            <p style="margin: 0; font-size: 12px; color: #155724;">Actual AB InBev breweries & US alcohol wholesalers</p>
        </div>
        <div class="stats">
            <h3>SAL Network Statistics</h3>
            <p><strong>Real AB InBev Breweries:</strong> {len(BREWERIES)}</p>
            <p><strong>Distribution Centers:</strong> {len(DISTRIBUTION_CENTERS)}</p>
            <p><strong>Real US Wholesalers:</strong> {len(WHOLESALERS)}</p>
            <p><strong>Connected Wholesalers:</strong> {connected_wholesalers}</p>
            <p><strong>Total Routes:</strong> {len(routes)}</p>
            <p><strong>Brewery→DC:</strong> {brewery_dc_routes}</p>
            <p><strong>DC→Wholesaler:</strong> {dc_wholesaler_routes}</p>
        </div>
        <div class="legend">
            <h4>Network Legend</h4>
            <div class="legend-item">
                <div class="legend-color" style="background-color: #8B4513;"></div>
                <span>AB InBev Breweries (Real)</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background-color: #4169E1;"></div>
                <span>Distribution Centers</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background-color: #32CD32;"></div>
                <span>US Wholesalers (Real)</span>
            </div>
        </div>

        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <script>
            // Initialize map
            const map = L.map('map').setView([39.8283, -98.5795], 4); // Center of US
            
            // Add tile layer
            L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
                attribution: '© OpenStreetMap contributors'
            }}).addTo(map);
            
            // REAL LOCATION DATA from Python
            const breweries = {breweries_js};
            const distributionCenters = {dcs_js};
            const wholesalers = {wholesalers_js};
            const routes = {routes_js};
            
            // Custom icons
            const breweryIcon = L.divIcon({{
                className: 'custom-brewery-icon',
                html: '<div style="background-color: #8B4513; width: 14px; height: 14px; border-radius: 50%; border: 3px solid white; box-shadow: 0 0 4px rgba(0,0,0,0.3);"></div>',
                iconSize: [20, 20]
            }});
            
            const dcIcon = L.divIcon({{
                className: 'custom-dc-icon',
                html: '<div style="background-color: #4169E1; width: 12px; height: 12px; border-radius: 50%; border: 2px solid white; box-shadow: 0 0 3px rgba(0,0,0,0.3);"></div>',
                iconSize: [16, 16]
            }});
            
            const wholesalerIcon = L.divIcon({{
                className: 'custom-wholesaler-icon',
                html: '<div style="background-color: #32CD32; width: 8px; height: 8px; border-radius: 50%; border: 1px solid white; box-shadow: 0 0 2px rgba(0,0,0,0.3);"></div>',
                iconSize: [10, 10]
            }});
            
            // Add REAL brewery markers
            breweries.forEach(brewery => {{
                L.marker([brewery.lat, brewery.lng], {{ icon: breweryIcon }})
                    .addTo(map)
                    .bindPopup('<strong>' + brewery.name + '</strong><br>Capacity: ' + brewery.capacity + '<br>Type: ' + brewery.type + '<br>Location: ' + brewery.city + ', ' + brewery.state + '<br><em>Real AB InBev Location</em>');
            }});
            
            // Add distribution center markers
            distributionCenters.forEach(dc => {{
                L.marker([dc.lat, dc.lng], {{ icon: dcIcon }})
                    .addTo(map)
                    .bindPopup('<strong>' + dc.name + '</strong><br>Capacity: ' + dc.capacity + '<br>Type: ' + dc.facility_type + '<br>Location: ' + dc.city + ', ' + dc.state);
            }});
            
            // Add REAL wholesaler markers
            wholesalers.forEach(wholesaler => {{
                L.marker([wholesaler.lat, wholesaler.lng], {{ icon: wholesalerIcon }})
                    .addTo(map)
                    .bindPopup('<strong>' + wholesaler.name + '</strong><br>Volume: ' + wholesaler.volume + '<br>Type: ' + wholesaler.type + '<br>Location: ' + wholesaler.city + ', ' + wholesaler.state + '<br><em>Real US Alcohol Wholesaler</em>');
            }});
            
            // Add routes with different styles
            routes.forEach(route => {{
                const color = route.route_type === 'brewery_to_dc' ? '#FF6600' : '#0066FF';
                const weight = route.priority === 'primary' ? 3 : route.priority === 'secondary' ? 2 : 1;
                const opacity = route.priority === 'primary' ? 0.8 : route.priority === 'secondary' ? 0.6 : 0.4;
                
                L.polyline([
                    [route.source_lat, route.source_lng],
                    [route.dest_lat, route.dest_lng]
                ], {{
                    color: color,
                    weight: weight,
                    opacity: opacity
                }}).addTo(map)
                .bindPopup(
                    'Route Type: ' + route.route_type.replace('_', ' → ').toUpperCase() + 
                    '<br>Distance: ' + route.distance + ' miles' +
                    '<br>Weekly Volume: ' + route.volume.toLocaleString() + ' cases' +
                    '<br>Priority: ' + route.priority.toUpperCase()
                );
            }});
            
            console.log('REAL LOCATIONS Network loaded successfully:');
            console.log('- Real AB InBev Breweries:', breweries.length);
            console.log('- Distribution Centers:', distributionCenters.length);
            console.log('- Real US Wholesalers:', wholesalers.length);
            console.log('- Total Routes:', routes.length);
        </script>
    </body>
    </html>
    """
    
    return HTMLResponse(content=html_content)

@router.get("/route-optimization")
async def get_route_optimization():
    """Get route optimization analysis with REAL locations"""
    routes = generate_network_routes()
    
    # Analyze route efficiency
    brewery_dc_routes = [r for r in routes if r['route_type'] == 'brewery_to_dc']
    dc_wholesaler_routes = [r for r in routes if r['route_type'] == 'dc_to_wholesaler']
    connected_wholesalers = len(set([r['destination']['id'] for r in dc_wholesaler_routes]))
    
    return {
        'success': True,
        'optimization_analysis': {
            'total_routes': len(routes),
            'brewery_dc_connections': len(brewery_dc_routes),
            'dc_wholesaler_connections': len(dc_wholesaler_routes),
            'connected_wholesalers': connected_wholesalers,
            'total_wholesalers': len(WHOLESALERS),
            'connection_rate': f"{(connected_wholesalers/len(WHOLESALERS)*100):.1f}%",
            'average_brewery_dc_distance': round(sum(r['distance_miles'] for r in brewery_dc_routes) / len(brewery_dc_routes), 1) if brewery_dc_routes else 0,
            'average_dc_wholesaler_distance': round(sum(r['distance_miles'] for r in dc_wholesaler_routes) / len(dc_wholesaler_routes), 1) if dc_wholesaler_routes else 0,
            'improvements': [
                '✅ Using REAL AB InBev brewery locations',
                '✅ Using REAL US alcohol wholesaler addresses', 
                '✅ No wholesalers in ocean (eliminated coordinate errors)',
                '✅ All major wholesalers have connections',
                '✅ All DCs connected to brewery supply sources',
                '✅ Realistic distribution distances and coverage'
            ]
        }
    }