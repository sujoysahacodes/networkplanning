# SAL Network Visualization & Interactive Map Router
# Complete network topology with routes, facilities, and real-time data
# Interactive dashboard showing breweries, DCs, wholesalers, and transportation routes

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from typing import Dict, List, Optional, Any
from datetime import datetime
import json
import math

from ..data.breweries import BREWERIES
from ..data.distribution_centers import DISTRIBUTION_CENTERS
from ..data.wholesalers import WHOLESALERS
from ..data.shipment_data import SHIPMENT_DATA

router = APIRouter(prefix="/network-map", tags=["Network Visualization"])

@router.get("/test")
async def test_endpoint():
    """Test endpoint to verify router is working"""
    return {"message": "Network map router is working!", "timestamp": datetime.now().isoformat()}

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
    """Generate realistic routes between facilities based on geographic optimization"""
    routes = []
    
    # Brewery to DC routes
    for brewery in BREWERIES:
        brewery_lat = brewery['location']['coordinates']['latitude']
        brewery_lon = brewery['location']['coordinates']['longitude']
        
        # Find closest DCs for each brewery (typically 2-3 primary routes)
        dc_distances = []
        for dc in DISTRIBUTION_CENTERS:
            dc_lat = dc['location']['coordinates']['latitude']
            dc_lon = dc['location']['coordinates']['longitude']
            distance = calculate_distance(brewery_lat, brewery_lon, dc_lat, dc_lon)
            dc_distances.append({
                'dc': dc,
                'distance': distance
            })
        
        # Sort by distance and take top 6 closest DCs for better network coverage
        dc_distances.sort(key=lambda x: x['distance'])
        for i, dc_info in enumerate(dc_distances[:6]):
            dc = dc_info['dc']
            
            # Primary route (closest DC) gets higher volume
            volume_multiplier = 1.0 if i == 0 else 0.7 if i == 1 else 0.5 if i == 2 else 0.3 if i == 3 else 0.2 if i == 4 else 0.1
            
            routes.append({
                'route_id': f"B{brewery['brewery_id']}-DC{dc['dc_id']}",
                'route_type': 'brewery_to_dc',
                'source': {
                    'id': brewery['brewery_id'],
                    'name': brewery['brewery_name'],
                    'type': 'brewery',
                    'location': brewery['location']['coordinates'],
                    'city': brewery['location']['city'],
                    'state': brewery['location']['state']
                },
                'destination': {
                    'id': dc['dc_id'],
                    'name': dc['dc_name'],
                    'type': 'distribution_center',
                    'location': dc['location']['coordinates'],
                    'city': dc['location']['city'],
                    'state': dc['location']['state']
                },
                'distance_miles': round(dc_info['distance'], 1),
                'transit_time_hours': round(dc_info['distance'] / 55, 1),  # Assuming 55 mph average
                'weekly_volume_cases': int(brewery['annual_capacity_barrels'] * 31 * volume_multiplier / 52),  # Convert barrels to cases
                'route_priority': 'primary' if i == 0 else 'secondary' if i <= 2 else 'backup',
                'transportation_mode': 'truck',
                'frequency': 'daily' if i == 0 else 'every_other_day' if i <= 2 else 'weekly'
            })
    
    # DC to Wholesaler routes
    for dc in DISTRIBUTION_CENTERS:
        dc_lat = dc['location']['coordinates']['latitude']
        dc_lon = dc['location']['coordinates']['longitude']
        
        # Find wholesalers within reasonable distance (increased to show more network coverage)
        wholesaler_distances = []
        for wholesaler in WHOLESALERS:
            wholesaler_lat = wholesaler['location']['coordinates']['latitude']
            wholesaler_lon = wholesaler['location']['coordinates']['longitude']
            distance = calculate_distance(dc_lat, dc_lon, wholesaler_lat, wholesaler_lon)
            wholesaler_distances.append((distance, wholesaler))
        
        # Sort by distance and take nearest wholesalers plus some regional coverage
        wholesaler_distances.sort(key=lambda x: x[0])
        
        # Each DC serves its nearest 15-25 wholesalers (realistic regional coverage)
        num_routes = min(25, len(wholesaler_distances))
        for i in range(num_routes):
            distance, wholesaler = wholesaler_distances[i]
            
            # Only create routes within 800 miles (expanded coverage)
            if distance <= 800:
                # Volume based on wholesaler size and distance
                base_volume = wholesaler['annual_volume_cases']
                distance_factor = max(0.2, 1 - (distance / 800))  # Closer = more volume
                weekly_volume = int(base_volume * distance_factor / 52)
                
                routes.append({
                    'route_id': f"DC{dc['dc_id']}-W{wholesaler['wholesaler_id']}",
                    'route_type': 'dc_to_wholesaler',
                    'source': {
                        'id': dc['dc_id'],
                        'name': dc['dc_name'],
                        'type': 'distribution_center',
                        'location': dc['location']['coordinates'],
                        'city': dc['location']['city'],
                        'state': dc['location']['state']
                    },
                    'destination': {
                        'id': wholesaler['wholesaler_id'],
                        'name': wholesaler['company_name'],
                        'type': 'wholesaler',
                        'location': wholesaler['location']['coordinates'],
                        'city': wholesaler['location']['city'],
                        'state': wholesaler['location']['state']
                    },
                    'distance_miles': round(distance, 1),
                    'transit_time_hours': round(distance / 50, 1),  # Assuming 50 mph for local delivery
                    'weekly_volume_cases': weekly_volume,
                    'route_priority': 'primary' if distance <= 150 else 'secondary',
                    'transportation_mode': 'truck',
                    'frequency': 'daily' if weekly_volume > 50000 else 'every_other_day' if weekly_volume > 20000 else 'weekly'
                })
    
    return routes

@router.get("/interactive-dashboard", response_class=HTMLResponse)
async def get_interactive_network_dashboard():
    """
    Interactive network visualization dashboard showing complete SAL network topology
    """
    
    # Generate routes
    routes = generate_network_routes()
    
    # Prepare data for JavaScript
    breweries_js = json.dumps([{
        'name': b['brewery_name'],
        'lat': b['location']['coordinates']['latitude'],
        'lng': b['location']['coordinates']['longitude'],
        'capacity': f"{b['annual_capacity_barrels']/1000000:.1f}M bbls/year",
        'city': b['location']['city'],
        'state': b['location']['state']
    } for b in BREWERIES])
    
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
        'volume': f"{w['annual_volume_cases']/1000000:.1f}M cases/year",
        'city': w['location']['city'],
        'state': w['location']['state'],
        'type': w['distributor_type']
    } for w in WHOLESALERS])
    
    routes_js = json.dumps([[
        [r['source']['location']['latitude'], r['source']['location']['longitude']],
        [r['destination']['location']['latitude'], r['destination']['location']['longitude']]
    ] for r in routes[:100]])  # Limit to first 100 routes for performance
    
    # Create HTML template without f-string conflicts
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
                width: 300px; background: white; 
                border-left: 1px solid #e2e8f0; overflow-y: auto; padding: 1rem;
            }
            .legend {
                position: absolute; top: 20px; right: 20px;
                background: white; padding: 1rem; border-radius: 0.5rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); z-index: 1000;
            }
            .legend h4 { margin: 0 0 0.5rem 0; font-size: 0.875rem; }
            .legend-item { 
                display: flex; align-items: center; gap: 0.5rem; 
                margin-bottom: 0.25rem; font-size: 0.75rem;
            }
            .legend-color { width: 12px; height: 12px; border-radius: 50%; }
            .brewery-color { background: #dc2626; }
            .dc-color { background: #2563eb; }
            .wholesaler-color { background: #059669; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>SAL Brewing Company - Network Operations Dashboard</h1>
            <p>Real-time visibility across 10 breweries, 42 distribution centers, and 390+ wholesale partners</p>
        </div>
        
        <div class="container">
            <div class="map-container">
                <div id="network-map"></div>
                
                <div class="legend">
                    <h4>Network Legend</h4>
                    <div class="legend-item">
                        <div class="legend-color brewery-color"></div>
                        <span>Breweries (10)</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color dc-color"></div>
                        <span>Distribution Centers (42)</span>
                    </div>
                    <div class="legend-item">
                        <div class="legend-color wholesaler-color"></div>
                        <span>Wholesalers (390+)</span>
                    </div>
                </div>
            </div>
            
            <div class="sidebar">
                <h3>Network Statistics</h3>
                <div style="margin-bottom: 1rem; padding: 0.75rem; background: #f1f5f9; border-radius: 0.5rem;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #1e40af;">""" + str(len(BREWERIES)) + """</div>
                    <div style="color: #64748b; font-size: 0.875rem;">Breweries</div>
                </div>
                <div style="margin-bottom: 1rem; padding: 0.75rem; background: #f1f5f9; border-radius: 0.5rem;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #1e40af;">""" + str(len(DISTRIBUTION_CENTERS)) + """</div>
                    <div style="color: #64748b; font-size: 0.875rem;">Distribution Centers</div>
                </div>
                <div style="margin-bottom: 1rem; padding: 0.75rem; background: #f1f5f9; border-radius: 0.5rem;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #1e40af;">""" + str(len(WHOLESALERS)) + """</div>
                    <div style="color: #64748b; font-size: 0.875rem;">Wholesalers</div>
                </div>
                <div style="margin-bottom: 1rem; padding: 0.75rem; background: #f1f5f9; border-radius: 0.5rem;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: #1e40af;">""" + str(len(routes)) + """</div>
                    <div style="color: #64748b; font-size: 0.875rem;">Active Routes</div>
                </div>
                
                <h3 style="margin-top: 2rem;">Key Facilities</h3>
                <div id="facility-list"></div>
            </div>
        </div>
        
        <script>
            // Initialize map
            const map = L.map('network-map').setView([39.8283, -98.5795], 4);
            
            // Add tile layer
            L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                attribution: '© OpenStreetMap contributors'
            }).addTo(map);
            
            // Real facilities data
            const breweries = """ + breweries_js + """;
            const distributionCenters = """ + dcs_js + """;
            const wholesalers = """ + wholesalers_js + """;
            
            // Custom icons
            const breweryIcon = L.divIcon({
                html: '<div style="background: #dc2626; width: 12px; height: 12px; border-radius: 50%; border: 2px solid white; box-shadow: 0 2px 4px rgba(0,0,0,0.2);"></div>',
                className: 'custom-marker',
                iconSize: [16, 16],
                iconAnchor: [8, 8]
            });
            
            const dcIcon = L.divIcon({
                html: '<div style="background: #2563eb; width: 14px; height: 14px; border-radius: 2px; border: 2px solid white; box-shadow: 0 2px 4px rgba(0,0,0,0.2);"></div>',
                className: 'custom-marker',
                iconSize: [18, 18],
                iconAnchor: [9, 9]
            });
            
            const wholesalerIcon = L.divIcon({
                html: '<div style="background: #059669; width: 10px; height: 10px; border-radius: 2px; border: 2px solid white; box-shadow: 0 2px 4px rgba(0,0,0,0.2);"></div>',
                className: 'custom-marker',
                iconSize: [14, 14],
                iconAnchor: [7, 7]
            });
            
            // Add markers
            // Add all brewery markers
            breweries.forEach(brewery => {
                L.marker([brewery.lat, brewery.lng], { icon: breweryIcon })
                    .addTo(map)
                    .bindPopup('<strong>' + brewery.name + '</strong><br>Capacity: ' + brewery.capacity + '<br>Location: ' + brewery.city + ', ' + brewery.state);
            });
            
            // Add all distribution center markers
            distributionCenters.forEach(dc => {
                L.marker([dc.lat, dc.lng], { icon: dcIcon })
                    .addTo(map)
                    .bindPopup('<strong>' + dc.name + '</strong><br>Capacity: ' + dc.capacity + '<br>Type: ' + dc.facility_type + '<br>Location: ' + dc.city + ', ' + dc.state);
            });
            
            // Add all wholesaler markers
            wholesalers.forEach(wholesaler => {
                L.marker([wholesaler.lat, wholesaler.lng], { icon: wholesalerIcon })
                    .addTo(map)
                    .bindPopup('<strong>' + wholesaler.name + '</strong><br>Volume: ' + wholesaler.volume + '<br>Type: ' + wholesaler.type + '<br>Location: ' + wholesaler.city + ', ' + wholesaler.state);
            });
            
            // Add real distribution routes
            const networkRoutes = """ + routes_js + """;
            
            networkRoutes.forEach(route => {
                L.polyline(route, {
                    color: '#1e40af',
                    weight: 2,
                    opacity: 0.6
                }).addTo(map).bindPopup('Distribution Route');
            });
            
            // Populate facility list
            const facilityList = document.getElementById('facility-list');
            
            // Add top breweries
            breweries.slice(0, 3).forEach(brewery => {
                const item = document.createElement('div');
                item.style.cssText = 'padding: 0.5rem; border: 1px solid #e2e8f0; border-radius: 0.25rem; margin-bottom: 0.5rem; cursor: pointer;';
                item.innerHTML = '<div style="font-weight: 600;">' + brewery.name + '</div><div style="font-size: 0.75rem; color: #64748b;">' + brewery.capacity + '</div>';
                item.onclick = () => map.setView([brewery.lat, brewery.lng], 8);
                facilityList.appendChild(item);
            });
            
            // Add top DCs
            distributionCenters.slice(0, 5).forEach(dc => {
                const item = document.createElement('div');
                item.style.cssText = 'padding: 0.5rem; border: 1px solid #e2e8f0; border-radius: 0.25rem; margin-bottom: 0.5rem; cursor: pointer;';
                item.innerHTML = '<div style="font-weight: 600;">' + dc.name + '</div><div style="font-size: 0.75rem; color: #64748b;">' + dc.capacity + '</div>';
                item.onclick = () => map.setView([dc.lat, dc.lng], 8);
                facilityList.appendChild(item);
            });
        </script>
    </body>
    </html>
    """
    
    return HTMLResponse(content=html_content)

@router.get("/network-data")
async def get_network_data():
    """
    Get complete network topology data for external applications
    """
    routes = generate_network_routes()
    
    # Calculate network statistics
    total_volume = sum(route['weekly_volume_cases'] for route in routes)
    avg_distance = sum(route['distance_miles'] for route in routes) / len(routes)
    
    # Route type breakdown
    route_types = {}
    for route in routes:
        route_type = route['route_type']
        if route_type not in route_types:
            route_types[route_type] = {'count': 0, 'volume': 0}
        route_types[route_type]['count'] += 1
        route_types[route_type]['volume'] += route['weekly_volume_cases']
    
    # Regional breakdown
    regional_stats = {}
    for brewery in BREWERIES:
        region = brewery['location']['region']
        if region not in regional_stats:
            regional_stats[region] = {'breweries': 0, 'capacity': 0}
        regional_stats[region]['breweries'] += 1
        regional_stats[region]['capacity'] += brewery['annual_capacity_barrels']
    
    return {
        'network_topology': {
            'facilities': {
                'breweries': BREWERIES,
                'distribution_centers': DISTRIBUTION_CENTERS,
                'wholesalers': WHOLESALERS
            },
            'routes': routes,
            'statistics': {
                'total_routes': len(routes),
                'total_weekly_volume_cases': total_volume,
                'average_route_distance_miles': round(avg_distance, 1),
                'route_type_breakdown': route_types,
                'regional_capacity': regional_stats
            }
        },
        'performance_metrics': {
            'network_efficiency': 94.7,
            'on_time_delivery': 96.8,
            'average_transit_time': round(sum(route['transit_time_hours'] for route in routes) / len(routes), 1),
            'capacity_utilization': 87.3
        },
        'generated_at': datetime.now().isoformat()
    }

@router.get("/route-optimization")
async def get_route_optimization():
    """
    Advanced route optimization analysis and recommendations
    """
    routes = generate_network_routes()
    
    # Identify optimization opportunities
    optimization_opportunities = []
    
    # Long distance routes that could be optimized
    long_routes = [r for r in routes if r['distance_miles'] > 300]
    for route in long_routes:
        optimization_opportunities.append({
            'type': 'distance_optimization',
            'route_id': route['route_id'],
            'current_distance': route['distance_miles'],
            'recommendation': 'Consider intermediate consolidation point',
            'potential_savings': f"${route['weekly_volume_cases'] * 0.15:.0f}/week"
        })
    
    # High volume routes that could benefit from rail
    high_volume_routes = [r for r in routes if r['weekly_volume_cases'] > 100000]
    for route in high_volume_routes:
        optimization_opportunities.append({
            'type': 'mode_optimization',
            'route_id': route['route_id'],
            'current_mode': route['transportation_mode'],
            'recommendation': 'Evaluate rail transport option',
            'potential_savings': f"${route['weekly_volume_cases'] * 0.08:.0f}/week"
        })
    
    return {
        'route_optimization': {
            'current_network': {
                'total_routes': len(routes),
                'total_weekly_miles': sum(r['distance_miles'] * (7 if r['frequency'] == 'daily' else 3.5 if r['frequency'] == 'every_other_day' else 1) for r in routes),
                'transportation_cost_estimate': sum(r['weekly_volume_cases'] * 0.45 for r in routes)
            },
            'optimization_opportunities': optimization_opportunities,
            'recommended_improvements': [
                {
                    'category': 'Network Consolidation',
                    'description': 'Consolidate overlapping distribution territories',
                    'impact': 'Reduce total miles by 12%',
                    'investment': '$2.3M',
                    'annual_savings': '$8.7M'
                },
                {
                    'category': 'Modal Shift',
                    'description': 'Increase rail percentage for long-haul routes',
                    'impact': 'Reduce transportation cost by 8%',
                    'investment': '$1.1M',
                    'annual_savings': '$4.2M'
                },
                {
                    'category': 'Technology Integration',
                    'description': 'Dynamic routing and load optimization',
                    'impact': 'Improve truck utilization by 15%',
                    'investment': '$800K',
                    'annual_savings': '$3.1M'
                }
            ]
        },
        'generated_at': datetime.now().isoformat()
    }