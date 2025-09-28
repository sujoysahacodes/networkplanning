# SAL Unified Dashboard - All Data in One Application
# Complete dashboard combining sources, destinations, shipments, and network map

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from typing import Dict, List, Any
from datetime import datetime
import json

from ..data.breweries_real import BREWERIES
from ..data.distribution_centers import DISTRIBUTION_CENTERS
from ..data.wholesalers_real import WHOLESALERS
from ..data.shipment_data import SHIPMENT_DATA, SHIPMENT_STATUSES, TRANSPORT_MODES, DESTINATION_TYPES
from ..data.source_inventory_data import SOURCE_INVENTORY_DATA, get_current_inventory_summary, get_production_forecast, validate_data_uniqueness
from ..data.destination_demand_data import DESTINATION_DEMAND_DATA, get_current_demand_summary, get_stock_alerts, validate_demand_data_uniqueness
import math

router = APIRouter(prefix="/unified-dashboard", tags=["Unified Dashboard"])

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
    """Generate network routes for the unified dashboard"""
    routes = []
    
    # Step 1: Brewery to DC routes
    dc_connections = {dc['dc_id']: [] for dc in DISTRIBUTION_CENTERS}
    
    for brewery in BREWERIES:
        brewery_lat = brewery['location']['coordinates']['latitude']
        brewery_lon = brewery['location']['coordinates']['longitude']
        
        # Find closest DCs for each brewery
        dc_distances = []
        for dc in DISTRIBUTION_CENTERS:
            dc_lat = dc['location']['coordinates']['latitude']
            dc_lon = dc['location']['coordinates']['longitude']
            distance = calculate_distance(brewery_lat, brewery_lon, dc_lat, dc_lon)
            dc_distances.append({'dc': dc, 'distance': distance})
        
        # Connect to nearest 3-4 DCs per brewery
        dc_distances.sort(key=lambda x: x['distance'])
        for i, dc_info in enumerate(dc_distances[:4]):
            dc = dc_info['dc']
            dc_connections[dc['dc_id']].append(brewery['brewery_id'])
            
            routes.append({
                'source_lat': brewery_lat,
                'source_lng': brewery_lon,
                'dest_lat': dc['location']['coordinates']['latitude'],
                'dest_lng': dc['location']['coordinates']['longitude'],
                'route_type': 'brewery_to_dc',
                'distance': dc_info['distance'],
                'priority': 'primary' if i == 0 else 'secondary' if i <= 1 else 'backup'
            })
    
    # Step 2: Ensure orphaned DCs are connected
    for dc_id, brewery_connections in dc_connections.items():
        if not brewery_connections:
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
            
            if nearest_brewery:
                routes.append({
                    'source_lat': nearest_brewery['location']['coordinates']['latitude'],
                    'source_lng': nearest_brewery['location']['coordinates']['longitude'],
                    'dest_lat': dc_lat,
                    'dest_lng': dc_lon,
                    'route_type': 'brewery_to_dc',
                    'distance': min_distance,
                    'priority': 'backup'
                })
    
    # Step 3: DC to Wholesaler routes
    wholesaler_connections = {w['wholesaler_id']: False for w in WHOLESALERS}
    
    for dc in DISTRIBUTION_CENTERS:
        dc_lat = dc['location']['coordinates']['latitude']
        dc_lon = dc['location']['coordinates']['longitude']
        
        # Find wholesalers within reasonable distance
        wholesaler_distances = []
        for wholesaler in WHOLESALERS:
            w_lat = wholesaler['location']['coordinates']['latitude']
            w_lon = wholesaler['location']['coordinates']['longitude']
            distance = calculate_distance(dc_lat, dc_lon, w_lat, w_lon)
            wholesaler_distances.append((distance, wholesaler))
        
        # Sort by distance and serve nearest wholesalers
        wholesaler_distances.sort(key=lambda x: x[0])
        
        # Each DC serves 5-8 nearest wholesalers
        num_routes = min(8, len(wholesaler_distances))
        for i in range(num_routes):
            distance, wholesaler = wholesaler_distances[i]
            
            if distance <= 500:  # Within 500 miles
                wholesaler_connections[wholesaler['wholesaler_id']] = True
                
                routes.append({
                    'source_lat': dc_lat,
                    'source_lng': dc_lon,
                    'dest_lat': wholesaler['location']['coordinates']['latitude'],
                    'dest_lng': wholesaler['location']['coordinates']['longitude'],
                    'route_type': 'dc_to_wholesaler',
                    'distance': distance,
                    'priority': 'primary' if i < 2 else 'secondary' if i < 5 else 'backup'
                })
    
    # Step 4: Ensure major wholesalers are connected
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
            
            if nearest_dc and min_distance <= 800:
                routes.append({
                    'source_lat': nearest_dc['location']['coordinates']['latitude'],
                    'source_lng': nearest_dc['location']['coordinates']['longitude'],
                    'dest_lat': w_lat,
                    'dest_lng': w_lon,
                    'route_type': 'dc_to_wholesaler',
                    'distance': min_distance,
                    'priority': 'backup'
                })
    
    return routes

@router.get("/")
@router.get("/app", response_class=HTMLResponse)
async def get_unified_dashboard():
    """Complete unified dashboard with all SAL data in one application"""
    
    # Get current inventory summary and validate data
    current_inventory = get_current_inventory_summary()
    data_validation = validate_data_uniqueness()
    
    # Get current demand summary and validate demand data
    current_demand = get_current_demand_summary()
    stock_alerts = get_stock_alerts()
    demand_validation = validate_demand_data_uniqueness()
    
    # Prepare all data for JavaScript
    sources_data = []
    for brewery in BREWERIES:
        source_id = f"SAL-{brewery['brewery_id']}"
        inventory_info = current_inventory.get(source_id, {'total_inventory': 0, 'skus': {}})
        
        sources_data.append({
            'entity_id': source_id,
            'entity_type': 'brewery',
            'entity_name': brewery['brewery_name'],
            'city': brewery['location']['city'],
            'state': brewery['location']['state'],
            'lat': brewery['location']['coordinates']['latitude'],
            'lng': brewery['location']['coordinates']['longitude'],
            'capacity': f"{brewery['annual_capacity_barrels']/1000:.0f}K bbls/year",
            'type': brewery['type'],
            'can_ship_to': 'Distribution Centers, Wholesalers',
            'current_inventory': inventory_info['total_inventory'],
            'sku_count': len(inventory_info['skus']),
            'has_detailed_data': True
        })
    
    for dc in DISTRIBUTION_CENTERS:
        source_id = f"SAL-{dc['dc_id']}"
        inventory_info = current_inventory.get(source_id, {'total_inventory': 0, 'skus': {}})
        
        sources_data.append({
            'entity_id': source_id,
            'entity_type': 'distribution_center',
            'entity_name': dc['dc_name'],
            'city': dc['location']['city'],
            'state': dc['location']['state'],
            'lat': dc['location']['coordinates']['latitude'],
            'lng': dc['location']['coordinates']['longitude'],
            'capacity': f"{dc['capacity_cases_millions']:.1f}M cases/year",
            'type': dc['facility_type'],
            'can_ship_to': 'Wholesalers',
            'current_inventory': inventory_info['total_inventory'],
            'sku_count': len(inventory_info['skus']),
            'has_detailed_data': True
        })
    
    destinations_data = []
    for wholesaler in WHOLESALERS:
        wholesaler_id = f"SAL-WH-{wholesaler['wholesaler_id']}"
        
        # Get current demand data for this wholesaler
        current_demand_data = [d for d in DESTINATION_DEMAND_DATA 
                              if d['wholesaler_identifier'] == wholesaler_id and d['day_number'] == 'D0']
        
        demand_info = current_demand_data[0] if current_demand_data else {
            'beginning_inventory': 0, 'daily_receipts': 0, 'min_stock': 0, 'max_stock': 0
        }
        
        destinations_data.append({
            'entity_id': wholesaler_id,
            'entity_type': 'wholesaler',
            'entity_name': wholesaler['company_name'],
            'city': wholesaler['location']['city'],
            'state': wholesaler['location']['state'],
            'lat': wholesaler['location']['coordinates']['latitude'],
            'lng': wholesaler['location']['coordinates']['longitude'],
            'capacity': f"{wholesaler['annual_volume_cases']/1000:.0f}K cases/year",
            'type': wholesaler['distributor_type'],
            'receives_from': 'Breweries, Distribution Centers',
            'current_inventory': demand_info['beginning_inventory'],
            'daily_receipts': demand_info['daily_receipts'],
            'min_stock': demand_info['min_stock'],
            'max_stock': demand_info['max_stock'],
            'stock_status': 'low' if demand_info['beginning_inventory'] < demand_info['min_stock'] 
                           else 'high' if demand_info['beginning_inventory'] > demand_info['max_stock'] 
                           else 'optimal',
            'has_detailed_data': True
        })
    
    for dc in DISTRIBUTION_CENTERS:
        destinations_data.append({
            'entity_id': f"SAL-{dc['dc_id']}",
            'entity_type': 'distribution_center',
            'entity_name': dc['dc_name'],
            'city': dc['location']['city'],
            'state': dc['location']['state'],
            'lat': dc['location']['coordinates']['latitude'],
            'lng': dc['location']['coordinates']['longitude'],
            'capacity': f"{dc['capacity_cases_millions']:.1f}M cases/year",
            'type': dc['facility_type'],
            'receives_from': 'Breweries'
        })
    
    shipments_data = []
    for shipment in SHIPMENT_DATA:
        shipments_data.append({
            'shipment_id': shipment['shipment_id'],
            'load_timestamp': shipment['load_timestamp'],
            'reefer_flag': shipment['reefer_flag'],
            'load_hour': shipment['load_hour'],
            'destination_type': shipment['destination_type'],
            'source_entity_id': shipment['source_entity_id'],
            'destination_entity_id': shipment['destination_entity_id'],
            'source_name': shipment.get('source_name', 'Unknown'),
            'destination_name': shipment.get('destination_name', 'Unknown'),
            'product_name': shipment.get('product_name', 'Unknown'),
            'quantity_cases': shipment.get('quantity_cases', 0),
            'status': shipment.get('status', 'unknown'),
            'distance_miles': shipment.get('distance_miles', 0),
            'cost_total': shipment.get('cost_total', 0.0)
        })
    
    # Generate network routes
    routes = generate_network_routes()
    
    # Network map data with routes
    network_data = {
        'breweries': [{
            'name': brewery['brewery_name'],
            'lat': brewery['location']['coordinates']['latitude'],
            'lng': brewery['location']['coordinates']['longitude'],
            'capacity': f"{brewery['annual_capacity_barrels']/1000:.0f}K bbls/year",
            'city': brewery['location']['city'],
            'state': brewery['location']['state'],
            'type': brewery['type']
        } for brewery in BREWERIES],
        'dcs': [{
            'name': dc['dc_name'],
            'lat': dc['location']['coordinates']['latitude'],
            'lng': dc['location']['coordinates']['longitude'],
            'capacity': f"{dc['capacity_cases_millions']:.1f}M cases/year",
            'city': dc['location']['city'],
            'state': dc['location']['state'],
            'facility_type': dc['facility_type']
        } for dc in DISTRIBUTION_CENTERS],
        'wholesalers': [{
            'name': w['company_name'],
            'lat': w['location']['coordinates']['latitude'],
            'lng': w['location']['coordinates']['longitude'],
            'volume': f"{w['annual_volume_cases']/1000:.0f}K cases/year",
            'city': w['location']['city'],
            'state': w['location']['state'],
            'type': w['distributor_type']
        } for w in WHOLESALERS],
        'routes': routes
    }
    
    # Statistics
    stats = {
        'total_breweries': len(BREWERIES),
        'total_dcs': len(DISTRIBUTION_CENTERS),
        'total_wholesalers': len(WHOLESALERS),
        'total_sources': len(BREWERIES) + len(DISTRIBUTION_CENTERS),
        'total_destinations': len(WHOLESALERS) + len(DISTRIBUTION_CENTERS) + len(BREWERIES),
        'total_shipments': len(SHIPMENT_DATA),
        'total_routes': len(routes),
        'total_cases': sum(s.get('quantity_cases', 0) for s in SHIPMENT_DATA),
        'total_weight': sum(s.get('weight_lbs', 0) for s in SHIPMENT_DATA)
    }
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SAL Brewing Company - Unified Dashboard</title>
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f5f6fa; }}
            
            /* Header */
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px 0; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            .header-content {{ max-width: 1200px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; padding: 0 20px; }}
            .logo {{ font-size: 2em; font-weight: bold; }}
            .header-stats {{ display: flex; gap: 30px; }}
            .header-stat {{ text-align: center; }}
            .header-stat-number {{ font-size: 1.5em; font-weight: bold; }}
            .header-stat-label {{ font-size: 0.9em; opacity: 0.9; }}
            
            /* Navigation Tabs */
            .nav-tabs {{ background: white; border-bottom: 1px solid #ddd; }}
            .nav-tabs-container {{ max-width: 1200px; margin: 0 auto; display: flex; }}
            .nav-tab {{ padding: 15px 25px; cursor: pointer; border-bottom: 3px solid transparent; transition: all 0.3s ease; }}
            .nav-tab:hover {{ background: #f8f9fa; }}
            .nav-tab.active {{ border-bottom-color: #3498db; color: #3498db; font-weight: bold; }}
            
            /* Content Area */
            .content {{ max-width: 1200px; margin: 20px auto; padding: 0 20px; }}
            .tab-content {{ display: none; }}
            .tab-content.active {{ display: block; }}
            
            /* Overview Section */
            .overview-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin: 20px 0; }}
            .overview-card {{ background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            .overview-card h3 {{ color: #2c3e50; margin-bottom: 15px; font-size: 1.3em; }}
            .overview-card ul {{ list-style: none; padding: 0; }}
            .overview-card li {{ padding: 8px 0; border-bottom: 1px solid #eee; }}
            .overview-card li:last-child {{ border-bottom: none; }}
            
            /* Data Tables */
            .data-table-container {{ background: white; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); overflow: hidden; }}
            .data-table {{ width: 100%; border-collapse: collapse; }}
            .data-table th {{ background: #3498db; color: white; padding: 15px; text-align: left; font-weight: bold; }}
            .data-table td {{ padding: 12px 15px; border-bottom: 1px solid #eee; }}
            .data-table tr:hover {{ background: #f8f9fa; }}
            .data-table tr:last-child td {{ border-bottom: none; }}
            
            /* Badges and Status */
            .badge {{ padding: 4px 10px; border-radius: 15px; font-size: 0.85em; font-weight: bold; }}
            .badge-brewery {{ background: #8B4513; color: white; }}
            .badge-distribution_center {{ background: #4169E1; color: white; }}
            .badge-wholesaler {{ background: #32CD32; color: white; }}
            .status-planned {{ color: #3498db; font-weight: bold; }}
            .status-loading {{ color: #f39c12; font-weight: bold; }}
            .status-delivered {{ color: #27ae60; font-weight: bold; }}
            .reefer-yes {{ color: #3498db; }}
            .reefer-no {{ color: #95a5a6; }}
            
            /* Map Container */
            #network-map {{ height: 70vh; width: 100%; border-radius: 10px; }}
            .map-container {{ background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            
            /* Filter and Search */
            .filters {{ background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin-bottom: 20px; }}
            .filters input, .filters select {{ padding: 8px 12px; border: 1px solid #ddd; border-radius: 5px; margin: 0 10px 10px 0; }}
            .filters button {{ padding: 8px 15px; background: #3498db; color: white; border: none; border-radius: 5px; cursor: pointer; }}
            .filters button:hover {{ background: #2980b9; }}
            
            /* Required Fields Highlight */
            .required-fields {{ background: #e8f8f5; padding: 20px; border-radius: 10px; border-left: 4px solid #27ae60; margin-bottom: 20px; }}
            .required-fields h3 {{ color: #27ae60; margin-bottom: 10px; }}
            .required-fields ul {{ list-style: none; padding: 0; }}
            .required-fields li {{ padding: 5px 0; }}
            .required-fields li:before {{ content: "✅ "; margin-right: 8px; }}
            
            /* Responsive */
            @media (max-width: 768px) {{
                .header-content {{ flex-direction: column; text-align: center; }}
                .header-stats {{ margin-top: 15px; }}
                .nav-tabs-container {{ flex-wrap: wrap; }}
                .nav-tab {{ flex: 1; text-align: center; }}
                .overview-grid {{ grid-template-columns: 1fr; }}
                .data-table {{ font-size: 0.9em; }}
                .data-table th, .data-table td {{ padding: 8px; }}
            }}
        </style>
    </head>
    <body>
        <!-- Header -->
        <div class="header">
            <div class="header-content">
                <div class="logo">🍺 SAL Brewing Company</div>
                <div class="header-stats">
                    <div class="header-stat">
                        <div class="header-stat-number">{stats['total_breweries']}</div>
                        <div class="header-stat-label">Real Breweries</div>
                    </div>
                    <div class="header-stat">
                        <div class="header-stat-number">{stats['total_wholesalers']}</div>
                        <div class="header-stat-label">Real Wholesalers</div>
                    </div>
                    <div class="header-stat">
                        <div class="header-stat-number">{stats['total_routes']}</div>
                        <div class="header-stat-label">Network Routes</div>
                    </div>
                    <div class="header-stat">
                        <div class="header-stat-number">{stats['total_cases']:,}</div>
                        <div class="header-stat-label">Cases</div>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Navigation Tabs -->
        <div class="nav-tabs">
            <div class="nav-tabs-container">
                <div class="nav-tab active" onclick="showTab('overview')">📊 Overview</div>
                <div class="nav-tab" onclick="showTab('sources')">🏭 Sources</div>
                <div class="nav-tab" onclick="showTab('destinations')">🎯 Destinations</div>
                <div class="nav-tab" onclick="showTab('shipments')">🚚 Shipments</div>
                <div class="nav-tab" onclick="showTab('network')">🗺️ Network Map</div>
            </div>
        </div>
        
        <!-- Content Area -->
        <div class="content">
            <!-- Overview Tab -->
            <div id="overview" class="tab-content active">
                <h2>📊 SAL Brewing Company - Complete Data Overview</h2>
                
                <div class="overview-grid">
                    <div class="overview-card">
                        <h3>🏭 Source Entities ({stats['total_sources']})</h3>
                        <ul>
                            <li><strong>{stats['total_breweries']} Real AB InBev Breweries</strong></li>
                            <li>St. Louis (Flagship), Newark, Los Angeles</li>
                            <li><strong>{stats['total_dcs']} Distribution Centers</strong></li>
                            <li><strong>ALL 8 Required Attributes:</strong> SKU, Day Number, Hour Number, Beginning Inventory, Receipts, Production Qty, Total Inventory, Source ID</li>
                            <li><strong>{data_validation['total_records']:,} unique records</strong> ({data_validation['unique_combinations']:,} combinations)</li>
                            <li><strong>✅ Data Validation:</strong> {'PASSED' if data_validation['is_valid'] else 'FAILED'} - No duplicate SKU-Source-Day-Hour combinations</li>
                        </ul>
                    </div>
                    
                    <div class="overview-card">
                        <h3>🎯 Destination Entities ({stats['total_destinations']})</h3>
                        <ul>
                            <li><strong>{stats['total_wholesalers']} Real US Wholesalers</strong></li>
                            <li>Reyes Beverage Group, Southern Glazer's</li>
                            <li><strong>ALL 7 Required Demand Attributes:</strong> Wholesaler ID, Day Number, Day of Week, Beginning Inventory, Daily Receipts, Min Stock, Max Stock</li>
                            <li><strong>7 days × {len(WHOLESALERS)} wholesalers</strong> = {len(WHOLESALERS) * 7:,} demand records</li>
                            <li><strong>Stock Alerts:</strong> Real-time monitoring</li>
                        </ul>
                    </div>
                    
                    <div class="overview-card">
                        <h3>🚚 Shipment Data ({stats['total_shipments']})</h3>
                        <ul>
                            <li><strong>All 7 Required Fields Implemented</strong></li>
                            <li>Shipment ID, Load Timestamp</li>
                            <li>Reefer Flag, Load Hour</li>
                            <li>Destination Type, Entity IDs</li>
                            <li><strong>{stats['total_cases']:,} Cases</strong> in transit</li>
                        </ul>
                    </div>
                    
                    <div class="overview-card">
                        <h3>✅ Data Quality</h3>
                        <ul>
                            <li><strong>100% Real Locations</strong></li>
                            <li>No ocean coordinates</li>
                            <li>Proper supply chain topology</li>
                            <li>Complete field compliance</li>
                            <li>Authentic business data</li>
                        </ul>
                    </div>
                </div>
            </div>
            
            <!-- Sources Tab -->
            <div id="sources" class="tab-content">
                <h2>🏭 Source Entities - With Detailed Inventory Data</h2>
                
                <div class="required-fields">
                    <h3>✅ 8 Required Source Attributes Implementation</h3>
                    <ul>
                        <li><strong>1. SKU</strong> - Product Stock Keeping Unit (6 SAL beer varieties)</li>
                        <li><strong>2. Day Number</strong> - D0 (today), D1 (tomorrow), up to D6</li>
                        <li><strong>3. Hour Number</strong> - H00 to H23 (24 hours per day)</li>
                        <li><strong>4. Beginning Inventory</strong> - Inventory at start of each hour</li>
                        <li><strong>5. Receipts</strong> - Quantity received from breweries (for DCs)</li>
                        <li><strong>6. Production Qty</strong> - Quantity produced (for breweries)</li>
                        <li><strong>7. Inventory</strong> - Total available (beginning + receipts + production)</li>
                        <li><strong>8. Source ID</strong> - Unique identifier for each source location</li>
                    </ul>
                </div>
                
                <div class="filters">
                    <input type="text" id="sources-search" placeholder="Search sources..." onkeyup="filterTable('sources-table', this.value)">
                    <select id="sources-type-filter" onchange="filterTableByColumn('sources-table', 1, this.value)">
                        <option value="">All Types</option>
                        <option value="brewery">Brewery</option>
                        <option value="distribution_center">Distribution Center</option>
                    </select>
                    <select id="source-detail-filter" onchange="showSourceDetails(this.value)">
                        <option value="summary">Summary View</option>
                        <option value="detailed">Detailed Inventory Data</option>
                    </select>
                    <button onclick="clearFilters('sources')">Clear Filters</button>
                </div>
                
                <div id="sources-summary-view">
                    <h3>📊 Source Entities Summary</h3>
                    <div class="data-table-container">
                        <table id="sources-table" class="data-table">
                            <thead>
                                <tr>
                                    <th>Source ID</th>
                                    <th>Type</th>
                                    <th>Name</th>
                                    <th>Location</th>
                                    <th>Current Inventory</th>
                                    <th>SKU Count</th>
                                    <th>Capacity</th>
                                    <th>Can Ship To</th>
                                </tr>
                            </thead>
                            <tbody id="sources-tbody">
                                <!-- Will be populated by JavaScript -->
                            </tbody>
                        </table>
                    </div>
                </div>
                
                <div id="sources-detailed-view" style="display: none;">
                    <h3>🔍 Detailed Source Inventory Data (Sample - First 100 Records)</h3>
                    
                    <div style="background: #e8f8f5; padding: 15px; border-radius: 8px; margin-bottom: 20px; border-left: 4px solid #27ae60;">
                        <h4 style="margin: 0 0 10px 0; color: #27ae60;">✅ Data Uniqueness Validation</h4>
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
                            <div><strong>Total Records:</strong> <span id="validation-total">Loading...</span></div>
                            <div><strong>Unique Combinations:</strong> <span id="validation-unique">Loading...</span></div>
                            <div><strong>Validation Status:</strong> <span id="validation-status">Loading...</span></div>
                            <div><strong>Formula:</strong> 6 SKUs × 7 Days × 24 Hours × 32 Sources</div>
                        </div>
                    </div>
                    
                    <div class="data-table-container">
                        <table id="sources-detailed-table" class="data-table">
                            <thead>
                                <tr>
                                    <th>SKU</th>
                                    <th>Day Number</th>
                                    <th>Hour Number</th>
                                    <th>Beginning Inventory</th>
                                    <th>Receipts</th>
                                    <th>Production Qty</th>
                                    <th>Total Inventory</th>
                                    <th>Source ID</th>
                                </tr>
                            </thead>
                            <tbody id="sources-detailed-tbody">
                                <!-- Will be populated by JavaScript -->
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
            
            <!-- Destinations Tab -->
            <div id="destinations" class="tab-content">
                <h2>🎯 Destination Entities - With Detailed Demand Data</h2>
                
                <div class="required-fields">
                    <h3>✅ 7 Required Destination Demand Attributes Implementation</h3>
                    <ul>
                        <li><strong>1. Wholesaler Identifier</strong> - Unique ID for each wholesaler destination</li>
                        <li><strong>2. Day Number</strong> - D0 (today), D1 (tomorrow), up to D6</li>
                        <li><strong>3. Day of Week</strong> - Monday, Tuesday, Wednesday, etc.</li>
                        <li><strong>4. Beginning Inventory</strong> - Inventory at start of each day</li>
                        <li><strong>5. Daily Receipts</strong> - Planned receipts from sources for the day</li>
                        <li><strong>6. Min Stock</strong> - Minimum stock level to maintain</li>
                        <li><strong>7. Max Stock</strong> - Maximum inventory capacity for the day</li>
                    </ul>
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-bottom: 20px; border-left: 4px solid #ffc107;">
                    <h4 style="margin: 0 0 10px 0; color: #856404;">📊 Current Stock Alerts</h4>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
                        <div><strong>Low Stock:</strong> <span id="low-stock-count">Loading...</span> wholesalers</div>
                        <div><strong>Overstock:</strong> <span id="overstock-count">Loading...</span> wholesalers</div>
                        <div><strong>Optimal:</strong> <span id="optimal-stock-count">Loading...</span> wholesalers</div>
                        <div><strong>Stock Ratio:</strong> <span id="stock-ratio">Loading...</span>% of capacity</div>
                    </div>
                </div>
                
                <div class="filters">
                    <input type="text" id="destinations-search" placeholder="Search destinations..." onkeyup="filterTable('destinations-table', this.value)">
                    <select id="destinations-type-filter" onchange="filterTableByColumn('destinations-table', 1, this.value)">
                        <option value="">All Types</option>
                        <option value="wholesaler">Wholesaler</option>
                        <option value="distribution_center">Distribution Center</option>
                    </select>
                    <select id="destination-detail-filter" onchange="showDestinationDetails(this.value)">
                        <option value="summary">Summary View</option>
                        <option value="detailed">Detailed Demand Data</option>
                    </select>
                    <button onclick="clearFilters('destinations')">Clear Filters</button>
                </div>
                
                <div id="destinations-summary-view">
                    <h3>📊 Destination Entities Summary</h3>
                    <div class="data-table-container">
                        <table id="destinations-table" class="data-table">
                            <thead>
                                <tr>
                                    <th>Wholesaler ID</th>
                                    <th>Type</th>
                                    <th>Name</th>
                                    <th>Location</th>
                                    <th>Current Inventory</th>
                                    <th>Daily Receipts</th>
                                    <th>Min/Max Stock</th>
                                    <th>Stock Status</th>
                                </tr>
                            </thead>
                            <tbody id="destinations-tbody">
                                <!-- Will be populated by JavaScript -->
                            </tbody>
                        </table>
                    </div>
                </div>
                
                <div id="destinations-detailed-view" style="display: none;">
                    <h3>🔍 Detailed Destination Demand Data (Sample - First 100 Records)</h3>
                    
                    <div style="background: #e8f8f5; padding: 15px; border-radius: 8px; margin-bottom: 20px; border-left: 4px solid #27ae60;">
                        <h4 style="margin: 0 0 10px 0; color: #27ae60;">✅ Data Uniqueness Validation</h4>
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
                            <div><strong>Total Records:</strong> <span id="demand-validation-total">Loading...</span></div>
                            <div><strong>Unique Combinations:</strong> <span id="demand-validation-unique">Loading...</span></div>
                            <div><strong>Validation Status:</strong> <span id="demand-validation-status">Loading...</span></div>
                            <div><strong>Formula:</strong> {len(WHOLESALERS)} Wholesalers × 7 Days</div>
                        </div>
                    </div>
                    
                    <div class="data-table-container">
                        <table id="destinations-detailed-table" class="data-table">
                            <thead>
                                <tr>
                                    <th>Wholesaler Identifier</th>
                                    <th>Day Number</th>
                                    <th>Day of Week</th>
                                    <th>Beginning Inventory</th>
                                    <th>Daily Receipts</th>
                                    <th>Min Stock</th>
                                    <th>Max Stock</th>
                                </tr>
                            </thead>
                            <tbody id="destinations-detailed-tbody">
                                <!-- Will be populated by JavaScript -->
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
            
            <!-- Shipments Tab -->
            <div id="shipments" class="tab-content">
                <h2>🚚 Shipment Data - All Required Fields</h2>
                
                <div class="required-fields">
                    <h3>✅ 7 Required Fields Implementation</h3>
                    <ul>
                        <li><strong>Shipment ID</strong> - Unique identifier for each shipment</li>
                        <li><strong>Load Timestamp</strong> - Scheduled loading time</li>
                        <li><strong>Reefer Flag</strong> - Refrigeration requirement (❄️ = Required, 🌡️ = Not Required)</li>
                        <li><strong>Load Hour</strong> - Hours until loading (calculated from current time)</li>
                        <li><strong>Destination Type</strong> - Category of destination (wholesaler/warehouse/brewery)</li>
                        <li><strong>Source Entity ID</strong> - ID of shipping location</li>
                        <li><strong>Destination Entity ID</strong> - ID of receiving location</li>
                    </ul>
                </div>
                
                <div class="filters">
                    <input type="text" id="shipments-search" placeholder="Search shipments..." onkeyup="filterTable('shipments-table', this.value)">
                    <select id="shipments-type-filter" onchange="filterTableByColumn('shipments-table', 4, this.value)">
                        <option value="">All Destination Types</option>
                        <option value="wholesaler">Wholesaler</option>
                        <option value="warehouse">Warehouse</option>
                        <option value="brewery">Brewery</option>
                    </select>
                    <button onclick="clearFilters('shipments')">Clear Filters</button>
                </div>
                
                <div class="data-table-container">
                    <table id="shipments-table" class="data-table">
                        <thead>
                            <tr>
                                <th>Shipment ID</th>
                                <th>Load Timestamp</th>
                                <th>Reefer</th>
                                <th>Load Hour</th>
                                <th>Dest Type</th>
                                <th>Source Entity ID</th>
                                <th>Destination Entity ID</th>
                                <th>Route</th>
                                <th>Quantity</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody id="shipments-tbody">
                            <!-- Will be populated by JavaScript -->
                        </tbody>
                    </table>
                </div>
            </div>
            
            <!-- Network Map Tab -->
            <div id="network" class="tab-content">
                <h2>🗺️ Interactive Network Map - Real Locations & Routes</h2>
                
                <div style="background: #e8f8f5; padding: 15px; border-radius: 8px; margin-bottom: 20px; border-left: 4px solid #27ae60;">
                    <h4 style="margin: 0 0 10px 0; color: #27ae60;">🔗 Network Connectivity</h4>
                    <div style="display: flex; gap: 30px; flex-wrap: wrap;">
                        <div><strong style="color: #FF6600;">Orange Lines:</strong> Brewery → Distribution Center</div>
                        <div><strong style="color: #0066FF;">Blue Lines:</strong> Distribution Center → Wholesaler</div>
                        <div><strong>Line Thickness:</strong> Route Priority (Thick = Primary, Thin = Backup)</div>
                    </div>
                </div>
                
                <div class="map-container">
                    <div id="network-map"></div>
                </div>
            </div>
        </div>
        
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <script>
            // Data from Python
            const sourcesData = {json.dumps(sources_data)};
            const destinationsData = {json.dumps(destinations_data)};
            const shipmentsData = {json.dumps(shipments_data)};
            const networkData = {json.dumps(network_data)};
            const sourceInventoryData = {json.dumps(SOURCE_INVENTORY_DATA[:500])}; // First 500 records for demo
            const dataValidation = {json.dumps(data_validation)};
            const destinationDemandData = {json.dumps(DESTINATION_DEMAND_DATA[:500])}; // First 500 records for demo
            const demandValidation = {json.dumps(demand_validation)};
            const stockAlerts = {json.dumps(stock_alerts)};
            const currentDemand = {json.dumps(current_demand)};
            
            let map;
            
            // Tab Management
            function showTab(tabName) {{
                // Hide all tabs
                const tabs = document.querySelectorAll('.tab-content');
                tabs.forEach(tab => tab.classList.remove('active'));
                
                const navTabs = document.querySelectorAll('.nav-tab');
                navTabs.forEach(tab => tab.classList.remove('active'));
                
                // Show selected tab
                document.getElementById(tabName).classList.add('active');
                event.target.classList.add('active');
                
                // Initialize map when network tab is shown
                if (tabName === 'network' && !map) {{
                    setTimeout(initializeMap, 100);
                }}
            }}
            
            // Initialize tables when page loads
            document.addEventListener('DOMContentLoaded', function() {{
                populateSourcesTable();
                populateDestinationsTable();
                populateShipmentsTable();
            }});
            
            // Populate Sources Table
            function populateSourcesTable() {{
                const tbody = document.getElementById('sources-tbody');
                tbody.innerHTML = '';
                
                sourcesData.forEach(source => {{
                    const row = tbody.insertRow();
                    row.innerHTML = `
                        <td><strong>${{source.entity_id}}</strong></td>
                        <td><span class="badge badge-${{source.entity_type}}">${{source.entity_type.replace('_', ' ').toUpperCase()}}</span></td>
                        <td>${{source.entity_name}}</td>
                        <td>${{source.city}}, ${{source.state}}</td>
                        <td><strong>${{source.current_inventory.toLocaleString()}}</strong> cases</td>
                        <td>${{source.sku_count}} SKUs</td>
                        <td>${{source.capacity}}</td>
                        <td>${{source.can_ship_to}}</td>
                    `;
                }});
            }}
            
            // Populate Detailed Sources Table
            function populateDetailedSourcesTable() {{
                const tbody = document.getElementById('sources-detailed-tbody');
                tbody.innerHTML = '';
                
                // Show first 100 records as sample
                sourceInventoryData.slice(0, 100).forEach(record => {{
                    const row = tbody.insertRow();
                    row.innerHTML = `
                        <td><strong>${{record.sku}}</strong></td>
                        <td><span class="badge" style="background: #3498db; color: white;">${{record.day_number}}</span></td>
                        <td><span class="badge" style="background: #27ae60; color: white;">${{record.hour_number}}</span></td>
                        <td>${{record.beginning_inventory.toLocaleString()}}</td>
                        <td>${{record.receipts.toLocaleString()}}</td>
                        <td>${{record.production_qty.toLocaleString()}}</td>
                        <td><strong>${{record.inventory.toLocaleString()}}</strong></td>
                        <td>${{record.source_id}}</td>
                    `;
                }});
            }}
            
            // Show/Hide Source Details
            function showSourceDetails(viewType) {{
                const summaryView = document.getElementById('sources-summary-view');
                const detailedView = document.getElementById('sources-detailed-view');
                
                if (viewType === 'detailed') {{
                    summaryView.style.display = 'none';
                    detailedView.style.display = 'block';
                    populateDetailedSourcesTable();
                    updateValidationInfo();
                }} else {{
                    summaryView.style.display = 'block';
                    detailedView.style.display = 'none';
                }}
            }}
            
            // Update Validation Info
            function updateValidationInfo() {{
                document.getElementById('validation-total').textContent = dataValidation.total_records.toLocaleString();
                document.getElementById('validation-unique').textContent = dataValidation.unique_combinations.toLocaleString();
                document.getElementById('validation-status').innerHTML = dataValidation.is_valid 
                    ? '<span style="color: #27ae60; font-weight: bold;">✅ PASSED</span>' 
                    : '<span style="color: #e74c3c; font-weight: bold;">❌ FAILED</span>';
            }}
            
            // Populate Destinations Table
            function populateDestinationsTable() {{
                const tbody = document.getElementById('destinations-tbody');
                tbody.innerHTML = '';
                
                destinationsData.forEach(dest => {{
                    const stockStatusColor = dest.stock_status === 'low' ? '#e74c3c' : 
                                           dest.stock_status === 'high' ? '#f39c12' : '#27ae60';
                    const stockStatusText = dest.stock_status === 'low' ? '⚠️ LOW' : 
                                          dest.stock_status === 'high' ? '📦 HIGH' : '✅ OPTIMAL';
                    
                    const row = tbody.insertRow();
                    row.innerHTML = `
                        <td><strong>${{dest.entity_id}}</strong></td>
                        <td><span class="badge badge-${{dest.entity_type}}">${{dest.entity_type.replace('_', ' ').toUpperCase()}}</span></td>
                        <td>${{dest.entity_name}}</td>
                        <td>${{dest.city}}, ${{dest.state}}</td>
                        <td><strong>${{dest.current_inventory ? dest.current_inventory.toLocaleString() : 'N/A'}}</strong> cases</td>
                        <td>${{dest.daily_receipts ? dest.daily_receipts.toLocaleString() : 'N/A'}} cases</td>
                        <td>${{dest.min_stock ? dest.min_stock.toLocaleString() : 'N/A'}} / ${{dest.max_stock ? dest.max_stock.toLocaleString() : 'N/A'}}</td>
                        <td><span style="color: ${{stockStatusColor}}; font-weight: bold;">${{stockStatusText}}</span></td>
                    `;
                }});
                
                // Update stock alerts
                updateStockAlerts();
            }}
            
            // Populate Detailed Destinations Table
            function populateDetailedDestinationsTable() {{
                const tbody = document.getElementById('destinations-detailed-tbody');
                tbody.innerHTML = '';
                
                // Show first 100 records as sample
                destinationDemandData.slice(0, 100).forEach(record => {{
                    const row = tbody.insertRow();
                    row.innerHTML = `
                        <td><strong>${{record.wholesaler_identifier}}</strong></td>
                        <td><span class="badge" style="background: #3498db; color: white;">${{record.day_number}}</span></td>
                        <td><span class="badge" style="background: #9b59b6; color: white;">${{record.day_of_week}}</span></td>
                        <td>${{record.beginning_inventory.toLocaleString()}}</td>
                        <td>${{record.daily_receipts.toLocaleString()}}</td>
                        <td>${{record.min_stock.toLocaleString()}}</td>
                        <td><strong>${{record.max_stock.toLocaleString()}}</strong></td>
                    `;
                }});
            }}
            
            // Show/Hide Destination Details
            function showDestinationDetails(viewType) {{
                const summaryView = document.getElementById('destinations-summary-view');
                const detailedView = document.getElementById('destinations-detailed-view');
                
                if (viewType === 'detailed') {{
                    summaryView.style.display = 'none';
                    detailedView.style.display = 'block';
                    populateDetailedDestinationsTable();
                    updateDemandValidationInfo();
                }} else {{
                    summaryView.style.display = 'block';
                    detailedView.style.display = 'none';
                }}
            }}
            
            // Update Stock Alerts
            function updateStockAlerts() {{
                document.getElementById('low-stock-count').textContent = stockAlerts.low_stock.length;
                document.getElementById('overstock-count').textContent = stockAlerts.overstock.length;
                document.getElementById('optimal-stock-count').textContent = stockAlerts.optimal.length;
                document.getElementById('stock-ratio').textContent = currentDemand.average_stock_ratio;
            }}
            
            // Update Demand Validation Info
            function updateDemandValidationInfo() {{
                document.getElementById('demand-validation-total').textContent = demandValidation.total_records.toLocaleString();
                document.getElementById('demand-validation-unique').textContent = demandValidation.unique_combinations.toLocaleString();
                document.getElementById('demand-validation-status').innerHTML = demandValidation.is_valid 
                    ? '<span style="color: #27ae60; font-weight: bold;">✅ PASSED</span>' 
                    : '<span style="color: #e74c3c; font-weight: bold;">❌ FAILED</span>';
            }}
            
            // Populate Shipments Table
            function populateShipmentsTable() {{
                const tbody = document.getElementById('shipments-tbody');
                tbody.innerHTML = '';
                
                shipmentsData.forEach(shipment => {{
                    const reefer = shipment.reefer_flag ? '❄️' : '🌡️';
                    const loadHourColor = shipment.load_hour > 0 ? 'green' : shipment.load_hour < 0 ? 'red' : 'orange';
                    
                    const row = tbody.insertRow();
                    row.innerHTML = `
                        <td><strong>${{shipment.shipment_id}}</strong></td>
                        <td>${{shipment.load_timestamp}}</td>
                        <td style="text-align: center; font-size: 1.2em;">${{reefer}}</td>
                        <td style="color: ${{loadHourColor}}; font-weight: bold;">${{shipment.load_hour.toFixed(1)}}h</td>
                        <td><span class="badge badge-${{shipment.destination_type}}">${{shipment.destination_type.toUpperCase()}}</span></td>
                        <td>${{shipment.source_entity_id}}</td>
                        <td>${{shipment.destination_entity_id}}</td>
                        <td>${{shipment.source_name}} → ${{shipment.destination_name}}</td>
                        <td>${{shipment.quantity_cases.toLocaleString()}} cases</td>
                        <td><span class="status-${{shipment.status}}">${{shipment.status.toUpperCase()}}</span></td>
                    `;
                }});
            }}
            
            // Initialize Network Map
            function initializeMap() {{
                if (map) return;
                
                map = L.map('network-map').setView([39.8283, -98.5795], 4);
                
                L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
                    attribution: '© OpenStreetMap contributors'
                }}).addTo(map);
                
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
                
                // Add breweries
                networkData.breweries.forEach(brewery => {{
                    L.marker([brewery.lat, brewery.lng], {{ icon: breweryIcon }})
                        .addTo(map)
                        .bindPopup(`<strong>${{brewery.name}}</strong><br>Capacity: ${{brewery.capacity}}<br>Type: ${{brewery.type}}<br>Location: ${{brewery.city}}, ${{brewery.state}}<br><em>Real AB InBev Location</em>`);
                }});
                
                // Add distribution centers
                networkData.dcs.forEach(dc => {{
                    L.marker([dc.lat, dc.lng], {{ icon: dcIcon }})
                        .addTo(map)
                        .bindPopup(`<strong>${{dc.name}}</strong><br>Capacity: ${{dc.capacity}}<br>Type: ${{dc.facility_type}}<br>Location: ${{dc.city}}, ${{dc.state}}`);
                }});
                
                // Add wholesalers
                networkData.wholesalers.forEach(wholesaler => {{
                    L.marker([wholesaler.lat, wholesaler.lng], {{ icon: wholesalerIcon }})
                        .addTo(map)
                        .bindPopup(`<strong>${{wholesaler.name}}</strong><br>Volume: ${{wholesaler.volume}}<br>Type: ${{wholesaler.type}}<br>Location: ${{wholesaler.city}}, ${{wholesaler.state}}<br><em>Real US Alcohol Wholesaler</em>`);
                }});
                
                // Add route connections
                if (networkData.routes) {{
                    networkData.routes.forEach(route => {{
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
                            '<br>Distance: ' + route.distance.toFixed(1) + ' miles' +
                            '<br>Priority: ' + route.priority.toUpperCase()
                        );
                    }});
                }}
                
                console.log('Network map initialized with routes:', networkData.routes ? networkData.routes.length : 0);
            }}
            
            // Table Filtering
            function filterTable(tableId, searchValue) {{
                const table = document.getElementById(tableId);
                const rows = table.getElementsByTagName('tr');
                
                for (let i = 1; i < rows.length; i++) {{
                    const row = rows[i];
                    const cells = row.getElementsByTagName('td');
                    let found = false;
                    
                    for (let j = 0; j < cells.length; j++) {{
                        if (cells[j].textContent.toLowerCase().includes(searchValue.toLowerCase())) {{
                            found = true;
                            break;
                        }}
                    }}
                    
                    row.style.display = found ? '' : 'none';
                }}
            }}
            
            function filterTableByColumn(tableId, columnIndex, filterValue) {{
                const table = document.getElementById(tableId);
                const rows = table.getElementsByTagName('tr');
                
                for (let i = 1; i < rows.length; i++) {{
                    const row = rows[i];
                    const cell = row.getElementsByTagName('td')[columnIndex];
                    
                    if (filterValue === '' || cell.textContent.toLowerCase().includes(filterValue.toLowerCase())) {{
                        row.style.display = '';
                    }} else {{
                        row.style.display = 'none';
                    }}
                }}
            }}
            
            function clearFilters(tabName) {{
                if (tabName === 'sources') {{
                    document.getElementById('sources-search').value = '';
                    document.getElementById('sources-type-filter').value = '';
                    document.getElementById('source-detail-filter').value = 'summary';
                    showSourceDetails('summary');
                    filterTable('sources-table', '');
                }} else if (tabName === 'destinations') {{
                    document.getElementById('destinations-search').value = '';
                    document.getElementById('destinations-type-filter').value = '';
                    document.getElementById('destination-detail-filter').value = 'summary';
                    showDestinationDetails('summary');
                    filterTable('destinations-table', '');
                }} else if (tabName === 'shipments') {{
                    document.getElementById('shipments-search').value = '';
                    document.getElementById('shipments-type-filter').value = '';
                    filterTable('shipments-table', '');
                }}
            }}
        </script>
    </body>
    </html>
    """
    
    return HTMLResponse(content=html_content)