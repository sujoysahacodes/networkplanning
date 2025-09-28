# SAL Shipment Data
# Enhanced shipment tracking with all required fields for network planning
# Includes load timing, refrigeration requirements, and entity relationships

from datetime import datetime, timedelta

# Current timestamp for load hour calculations
CURRENT_TIME = datetime(2025, 9, 28, 10, 0, 0)  # Current time: Sept 28, 2025 10:00 AM

# Shipment status definitions
SHIPMENT_STATUSES = {
    'planned': 'Shipment planned but not yet dispatched',
    'loading': 'Shipment being loaded at origin',
    'dispatched': 'Shipment has left origin facility',
    'in_transit': 'Shipment is en route to destination',
    'delivered': 'Shipment delivered successfully',
    'delayed': 'Shipment experiencing delays',
    'cancelled': 'Shipment cancelled',
    'returned': 'Shipment returned to origin'
}

# Transportation modes
TRANSPORT_MODES = {
    'truck_full': 'Full truckload (FTL)',
    'truck_ltl': 'Less than truckload (LTL)', 
    'rail': 'Rail transport',
    'intermodal': 'Truck-rail combination'
}

# Destination type definitions
DESTINATION_TYPES = {
    'wholesaler': 'Wholesale distribution partner',
    'warehouse': 'Distribution center or warehouse',
    'brewery': 'Brewery production facility'
}

# Helper function to calculate load hours remaining
def calculate_load_hours(load_timestamp, current_time=CURRENT_TIME):
    """Calculate hours remaining until load time"""
    if isinstance(load_timestamp, str):
        load_time = datetime.fromisoformat(load_timestamp.replace('Z', '+00:00'))
    else:
        load_time = load_timestamp
    
    if isinstance(current_time, str):
        current = datetime.fromisoformat(current_time.replace('Z', '+00:00'))
    else:
        current = current_time
    
    time_diff = load_time - current
    hours_remaining = time_diff.total_seconds() / 3600
    return round(hours_remaining, 2)

# Enhanced shipment data with all required fields
SHIPMENT_DATA = [
    # Brewery to Distribution Center shipments
    {
        'shipment_id': 'SAL-SH-280925-001',                           # 1. Shipment ID
        'load_timestamp': '2025-09-28T14:30:00',                     # 2. Load Timestamp
        'reefer_flag': True,                                         # 3. Reefer Flag (refrigeration required)
        'load_hour': calculate_load_hours('2025-09-28T14:30:00'),   # 4. Load Hour (time until loading)
        'destination_type': 'warehouse',                             # 5. Destination Type
        'source_entity_id': 'SAL-STL',                              # 6. Source Entity ID
        'destination_entity_id': 'SAL-DC-CHI',                      # 7. Destination Entity ID
        
        # Additional shipment details
        'shipment_type': 'brewery_to_dc',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'destination_name': 'SAL Chicago Distribution Center',
        'product_id': 'SAL-LAGER',
        'product_name': 'SAL Lager',
        'quantity_cases': 2400,
        'quantity_pallets': 100,
        'weight_lbs': 57600,
        'transport_mode': 'truck_full',
        'carrier': 'SAL Logistics',
        'truck_id': 'SAL-T-4892',
        'driver_id': 'DRV-2847',
        'planned_departure': '2025-09-28T15:00:00',
        'planned_arrival': '2025-09-28T20:30:00',
        'status': 'planned',
        'distance_miles': 295,
        'route': 'I-55 N to I-72 W to I-57 N',
        'cost_total': 1850.00,
        'priority': 'standard'
    },
    
    # Distribution Center to Wholesaler shipment
    {
        'shipment_id': 'SAL-SH-280925-002',                          # 1. Shipment ID
        'load_timestamp': '2025-09-28T11:15:00',                     # 2. Load Timestamp
        'reefer_flag': True,                                         # 3. Reefer Flag
        'load_hour': calculate_load_hours('2025-09-28T11:15:00'),   # 4. Load Hour
        'destination_type': 'wholesaler',                            # 5. Destination Type
        'source_entity_id': 'SAL-DC-ATL',                          # 6. Source Entity ID
        'destination_entity_id': 'SAL-WH-RNDC-SE',                 # 7. Destination Entity ID
        
        # Additional details
        'shipment_type': 'dc_to_wholesaler',
        'source_name': 'SAL Atlanta Distribution Center',
        'source_type': 'warehouse',
        'destination_name': 'Republic National Distributing Company - Southeast',
        'product_id': 'SAL-LIGHT',
        'product_name': 'SAL Light',
        'quantity_cases': 1800,
        'quantity_pallets': 75,
        'weight_lbs': 43200,
        'transport_mode': 'truck_full',
        'planned_departure': '2025-09-28T11:45:00',
        'planned_arrival': '2025-09-28T14:30:00',
        'status': 'loading',
        'distance_miles': 165,
        'cost_total': 1240.00,
        'priority': 'high'
    },
    
    # Brewery to Wholesaler direct shipment
    {
        'shipment_id': 'SAL-SH-280925-003',                          # 1. Shipment ID
        'load_timestamp': '2025-09-28T16:00:00',                     # 2. Load Timestamp
        'reefer_flag': False,                                        # 3. Reefer Flag (non-refrigerated)
        'load_hour': calculate_load_hours('2025-09-28T16:00:00'),   # 4. Load Hour
        'destination_type': 'wholesaler',                            # 5. Destination Type
        'source_entity_id': 'SAL-LA',                              # 6. Source Entity ID
        'destination_entity_id': 'SAL-WH-YOUNG-CA',               # 7. Destination Entity ID
        
        # Additional details
        'shipment_type': 'brewery_to_wholesaler',
        'source_name': 'SAL Los Angeles Brewery',
        'source_type': 'brewery',
        'destination_name': 'Young\'s Market Company - California',
        'product_id': 'SAL-WEST-COAST',
        'product_name': 'SAL West Coast IPA',
        'quantity_cases': 3200,
        'quantity_pallets': 133,
        'weight_lbs': 76800,
        'transport_mode': 'truck_full',
        'planned_departure': '2025-09-28T16:30:00',
        'planned_arrival': '2025-09-28T19:45:00',
        'status': 'planned',
        'distance_miles': 125,
        'cost_total': 2150.00,
        'priority': 'standard'
    },
    
    # Warehouse to Brewery transfer (return trip)
    {
        'shipment_id': 'SAL-SH-280925-004',                          # 1. Shipment ID
        'load_timestamp': '2025-09-28T08:30:00',                     # 2. Load Timestamp
        'reefer_flag': False,                                        # 3. Reefer Flag
        'load_hour': calculate_load_hours('2025-09-28T08:30:00'),   # 4. Load Hour (negative = already loading)
        'destination_type': 'brewery',                               # 5. Destination Type
        'source_entity_id': 'SAL-DC-NYC',                          # 6. Source Entity ID
        'destination_entity_id': 'SAL-NYC',                        # 7. Destination Entity ID
        
        # Additional details
        'shipment_type': 'warehouse_to_brewery',
        'source_name': 'SAL New York Distribution Center',
        'source_type': 'warehouse',
        'destination_name': 'SAL Brooklyn Brewery',
        'product_id': 'SAL-EMPTY-KEGS',
        'product_name': 'Empty Keg Returns',
        'quantity_cases': 0,
        'quantity_pallets': 45,
        'weight_lbs': 18000,
        'transport_mode': 'truck_full',
        'planned_departure': '2025-09-28T09:00:00',
        'planned_arrival': '2025-09-28T10:30:00',
        'status': 'loading',
        'distance_miles': 35,
        'cost_total': 420.00,
        'priority': 'low'
    },
    
    # Inter-brewery transfer
    {
        'shipment_id': 'SAL-SH-280925-005',                          # 1. Shipment ID
        'load_timestamp': '2025-09-28T13:00:00',                     # 2. Load Timestamp
        'reefer_flag': True,                                         # 3. Reefer Flag
        'load_hour': calculate_load_hours('2025-09-28T13:00:00'),   # 4. Load Hour
        'destination_type': 'brewery',                               # 5. Destination Type
        'source_entity_id': 'SAL-STL',                              # 6. Source Entity ID
        'destination_entity_id': 'SAL-MIL',                        # 7. Destination Entity ID
        
        # Additional details
        'shipment_type': 'brewery_to_brewery',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'destination_name': 'SAL Milwaukee Brewery',
        'product_id': 'SAL-SPECIALTY-INGREDIENTS',
        'product_name': 'Specialty Brewing Ingredients',
        'quantity_cases': 0,
        'quantity_pallets': 20,
        'weight_lbs': 12000,
        'transport_mode': 'truck_ltl',
        'planned_departure': '2025-09-28T13:30:00',
        'planned_arrival': '2025-09-28T19:00:00',
        'status': 'planned',
        'distance_miles': 350,
        'cost_total': 890.00,
        'priority': 'medium'
    },
    
    # Multi-product shipment with required fields
    {
        'shipment_id': 'SAL-SH-280925-006',                          # 1. Shipment ID
        'load_timestamp': '2025-09-28T12:00:00',                     # 2. Load Timestamp
        'reefer_flag': True,                                         # 3. Reefer Flag
        'load_hour': calculate_load_hours('2025-09-28T12:00:00'),   # 4. Load Hour
        'destination_type': 'wholesaler',                            # 5. Destination Type
        'source_entity_id': 'SAL-DC-LA',                           # 6. Source Entity ID
        'destination_entity_id': 'SAL-WH-YOUNG-CA',               # 7. Destination Entity ID
        
        # Additional details
        'shipment_type': 'dc_to_wholesaler',
        'source_name': 'SAL Los Angeles Distribution Center',
        'source_type': 'warehouse',
        'destination_name': 'Young\'s Market Company - California',
        'products': [
            {
                'product_id': 'SAL-LAGER',
                'product_name': 'SAL Lager',
                'quantity_cases': 1200,
                'quantity_pallets': 50
            },
            {
                'product_id': 'SAL-WEST-COAST',
                'product_name': 'West Coast SAL',
                'quantity_cases': 600,
                'quantity_pallets': 25
            }
        ],
        'total_quantity_cases': 1800,
        'total_quantity_pallets': 75,
        'weight_lbs': 43200,
        'transport_mode': 'truck_full',
        'planned_departure': '2025-09-28T12:30:00',
        'planned_arrival': '2025-09-28T15:00:00',
        'status': 'planned',
        'distance_miles': 45,
        'cost_total': 890.00,
        'priority': 'standard'
    },
    
    # Long-distance cross-country shipment
    {
        'shipment_id': 'SAL-SH-280925-007',                          # 1. Shipment ID
        'load_timestamp': '2025-09-29T06:00:00',                     # 2. Load Timestamp (next day)
        'reefer_flag': True,                                         # 3. Reefer Flag
        'load_hour': calculate_load_hours('2025-09-29T06:00:00'),   # 4. Load Hour (20 hours from now)
        'destination_type': 'warehouse',                             # 5. Destination Type
        'source_entity_id': 'SAL-STL',                              # 6. Source Entity ID
        'destination_entity_id': 'SAL-DC-SEA',                     # 7. Destination Entity ID
        
        # Additional details
        'shipment_type': 'brewery_to_dc',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'destination_name': 'SAL Seattle Distribution Center',
        'product_id': 'SAL-LAGER',
        'product_name': 'SAL Lager',
        'quantity_cases': 2400,
        'quantity_pallets': 100,
        'weight_lbs': 57600,
        'transport_mode': 'intermodal',
        'planned_departure': '2025-09-29T06:30:00',
        'planned_arrival': '2025-09-30T18:00:00',
        'status': 'planned',
        'distance_miles': 2150,
        'cost_total': 3200.00,
        'priority': 'standard'
    }
]

# Helper functions for shipment analysis
def get_shipments_by_status(status):
    """Get all shipments with a specific status"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['status'] == status]

def get_shipments_by_destination_type(dest_type):
    """Get all shipments going to a specific destination type"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['destination_type'] == dest_type]

def get_reefer_shipments():
    """Get all shipments requiring refrigeration"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['reefer_flag'] == True]

def get_urgent_loads():
    """Get shipments that need to be loaded soon (within 2 hours)"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['load_hour'] <= 2.0 and shipment['load_hour'] >= 0]

def get_overdue_loads():
    """Get shipments that should have already been loaded"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['load_hour'] < 0]

def get_shipments_by_source(source_entity_id):
    """Get all shipments from a specific source"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['source_entity_id'] == source_entity_id]

def get_shipments_by_destination(destination_entity_id):
    """Get all shipments to a specific destination"""
    return [shipment for shipment in SHIPMENT_DATA if shipment['destination_entity_id'] == destination_entity_id]

# Summary statistics
def get_shipment_summary():
    """Get comprehensive shipment summary statistics"""
    total_shipments = len(SHIPMENT_DATA)
    reefer_count = len(get_reefer_shipments())
    urgent_loads = len(get_urgent_loads())
    overdue_loads = len(get_overdue_loads())
    
    # Status breakdown
    status_counts = {}
    for status in ['planned', 'loading', 'dispatched', 'in_transit', 'delivered']:
        status_counts[status] = len(get_shipments_by_status(status))
    
    # Destination type breakdown
    dest_type_counts = {}
    for dest_type in ['wholesaler', 'warehouse', 'brewery']:
        dest_type_counts[dest_type] = len(get_shipments_by_destination_type(dest_type))
    
    return {
        'total_shipments': total_shipments,
        'reefer_shipments': reefer_count,
        'urgent_loads': urgent_loads,
        'overdue_loads': overdue_loads,
        'status_breakdown': status_counts,
        'destination_type_breakdown': dest_type_counts,
        'reefer_percentage': round((reefer_count / total_shipments) * 100, 1) if total_shipments > 0 else 0
    }

# Export data structure
SHIPMENT_DATA_EXPORT = {
    'metadata': {
        'data_type': 'shipment_tracking',
        'version': '2.0',
        'last_updated': '2025-09-28T10:00:00Z',
        'total_shipments': len(SHIPMENT_DATA),
        'current_time': CURRENT_TIME.isoformat(),
        'required_fields': [
            'shipment_id', 'load_timestamp', 'reefer_flag', 'load_hour',
            'destination_type', 'source_entity_id', 'destination_entity_id'
        ]
    },
    'shipments': SHIPMENT_DATA,
    'statuses': SHIPMENT_STATUSES,
    'transport_modes': TRANSPORT_MODES,
    'destination_types': DESTINATION_TYPES
}