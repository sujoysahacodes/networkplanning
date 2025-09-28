# SAL Source Inventory Planning Data
# Hourly inventory planning from breweries and distribution centers
# Structured with proper time-based inventory tracking

from datetime import datetime, timedelta

# Source location definitions
BREWERY_SOURCES = [
    'SAL-STL', 'SAL-FTW', 'SAL-MER', 'SAL-BAL', 'SAL-LA', 
    'SAL-JAX', 'SAL-CAR', 'SAL-WIL', 'SAL-COL', 'SAL-NEW'
]

DC_SOURCES = [
    'SAL-DC-ATL', 'SAL-DC-CHI', 'SAL-DC-DAL', 'SAL-DC-LA',
    'SAL-DC-NYC', 'SAL-DC-MIA', 'SAL-DC-DEN', 'SAL-DC-SEA'
]

# Product SKUs for inventory tracking
PRODUCT_SKUS = [
    'SAL-LAGER-12OZ-24PK', 'SAL-LAGER-16OZ-24PK', 'SAL-LAGER-DRAFT',
    'SAL-LIGHT-12OZ-24PK', 'SAL-LIGHT-16OZ-24PK', 'SAL-LIGHT-DRAFT',
    'SAL-PREMIUM-12OZ-12PK', 'SAL-MICHELOB-12OZ-12PK',
    'SAL-WEST-COAST-12OZ-24PK', 'SAL-TROPICAL-12OZ-24PK',
    'SAL-CRAFT-IPA-12OZ-6PK', 'SAL-CRAFT-WHEAT-12OZ-6PK',
    'SAL-SUMMER-12OZ-12PK', 'SAL-WINTER-12OZ-12PK'
]

# Structured Source Inventory Data with required fields including explicit source identifier
SOURCE_INVENTORY_DATA = [
    # SAL St. Louis Brewery - Day 0 (Today) - SAL Lager 12oz 24-pack
    {
        'source': 'SAL-STL',  # Primary source identifier - the key field you requested
        'source_id': 'SAL-STL',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',  # Today
        'hour_number': 8,    # 8 AM
        'beginning_inventory': 125000,
        'receipts': 0,  # Breweries don't receive, they produce
        'production_qty': 4500,
        'inventory': 129500,  # beginning_inventory + receipts + production_qty
        'timestamp': '2025-09-27T08:00:00',
        'capacity_utilization': 0.85,
        'packaging_line_status': 'active'
    },
    {
        'source': 'SAL-STL',
        'source_id': 'SAL-STL',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',  # Today
        'hour_number': 9,    # 9 AM
        'beginning_inventory': 129500,  # Previous hour's ending inventory
        'receipts': 0,
        'production_qty': 4500,
        'inventory': 134000,
        'timestamp': '2025-09-27T09:00:00',
        'capacity_utilization': 0.85,
        'packaging_line_status': 'active'
    },
    {
        'source': 'SAL-STL',
        'source_id': 'SAL-STL',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-LIGHT-12OZ-24PK',
        'day_number': 'D0',  # Today
        'hour_number': 8,    # 8 AM
        'beginning_inventory': 89000,
        'receipts': 0,
        'production_qty': 3800,
        'inventory': 92800,
        'timestamp': '2025-09-27T08:00:00',
        'capacity_utilization': 0.82,
        'packaging_line_status': 'active'
    },
    
    # SAL Atlanta DC - Day 0 - SAL Lager (receives from brewery)
    {
        'source': 'SAL-DC-ATL',
        'source_id': 'SAL-DC-ATL',
        'source_name': 'SAL Atlanta Distribution Center',
        'source_type': 'distribution_center',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',  # Today
        'hour_number': 8,    # 8 AM
        'beginning_inventory': 185000,
        'receipts': 2400,  # Shipment from SAL-CAR brewery
        'production_qty': 0,  # DCs don't produce
        'inventory': 187400,
        'timestamp': '2025-09-27T08:00:00',
        'storage_utilization': 0.72,
        'dock_utilization': 0.68,
        'primary_supplier': 'SAL-CAR'
    },
    {
        'source': 'SAL-DC-ATL',
        'source_id': 'SAL-DC-ATL',
        'source_name': 'SAL Atlanta Distribution Center',
        'source_type': 'distribution_center',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',  # Today
        'hour_number': 9,    # 9 AM
        'beginning_inventory': 187400,
        'receipts': 0,  # No receipt this hour
        'production_qty': 0,
        'inventory': 187400,
        'timestamp': '2025-09-27T09:00:00',
        'storage_utilization': 0.72,
        'dock_utilization': 0.68,
        'primary_supplier': 'SAL-CAR'
    },
    
    # SAL Fort Worth Brewery - Day 0 - SAL Lager
    {
        'source': 'SAL-FTW',
        'source_id': 'SAL-FTW',
        'source_name': 'SAL Fort Worth Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D0',
        'hour_number': 8,
        'beginning_inventory': 78000,
        'receipts': 0,
        'production_qty': 3200,
        'inventory': 81200,
        'timestamp': '2025-09-27T08:00:00',
        'capacity_utilization': 0.89,
        'packaging_line_status': 'active'
    },
    
    # SAL Chicago DC - Day 0 - SAL Light (receives from STL)
    {
        'source': 'SAL-DC-CHI',
        'source_id': 'SAL-DC-CHI',
        'source_name': 'SAL Chicago Distribution Center',
        'source_type': 'distribution_center',
        'sku': 'SAL-LIGHT-12OZ-24PK',
        'day_number': 'D0',
        'hour_number': 8,
        'beginning_inventory': 142000,
        'receipts': 1800,  # Shipment from SAL-STL
        'production_qty': 0,
        'inventory': 143800,
        'timestamp': '2025-09-27T08:00:00',
        'storage_utilization': 0.69,
        'dock_utilization': 0.71,
        'primary_supplier': 'SAL-STL'
    },
    
    # SAL Los Angeles Brewery - Day 0 - West Coast SAL (Maintenance Mode)
    {
        'source': 'SAL-LA',
        'source_id': 'SAL-LA',
        'source_name': 'SAL Van Nuys Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-WEST-COAST-12OZ-24PK',
        'day_number': 'D0',
        'hour_number': 8,
        'beginning_inventory': 52000,
        'receipts': 0,
        'production_qty': 0,  # Line down for maintenance
        'inventory': 52000,
        'timestamp': '2025-09-27T08:00:00',
        'capacity_utilization': 0.0,
        'packaging_line_status': 'maintenance'
    },
    
    # Day 1 (Tomorrow) Examples
    {
        'source': 'SAL-STL',
        'source_id': 'SAL-STL',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D1',  # Tomorrow
        'hour_number': 8,
        'beginning_inventory': 156000,  # Projected from D0 operations
        'receipts': 0,
        'production_qty': 4500,
        'inventory': 160500,
        'timestamp': '2025-09-28T08:00:00',
        'capacity_utilization': 0.85,
        'packaging_line_status': 'active'
    },
    {
        'source': 'SAL-DC-ATL',
        'source_id': 'SAL-DC-ATL',
        'source_name': 'SAL Atlanta Distribution Center',
        'source_type': 'distribution_center',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D1',  # Tomorrow
        'hour_number': 8,
        'beginning_inventory': 175000,  # After D0 shipments out
        'receipts': 3600,  # Scheduled receipt from brewery
        'production_qty': 0,
        'inventory': 178600,
        'timestamp': '2025-09-28T08:00:00',
        'storage_utilization': 0.71,
        'dock_utilization': 0.65,
        'primary_supplier': 'SAL-CAR'
    },
    
    # Day 2 Examples
    {
        'source': 'SAL-STL',
        'source_id': 'SAL-STL',
        'source_name': 'SAL St. Louis Brewery',
        'source_type': 'brewery',
        'sku': 'SAL-LAGER-12OZ-24PK',
        'day_number': 'D2',  # Day after tomorrow
        'hour_number': 8,
        'beginning_inventory': 168000,
        'receipts': 0,
        'production_qty': 4500,
        'inventory': 172500,
        'timestamp': '2025-09-29T08:00:00',
        'capacity_utilization': 0.85,
        'packaging_line_status': 'active'
    }
]

# Helper functions for data generation
def generate_day_numbers(days=7):
    """Generate day number labels (D0, D1, D2, etc.)"""
    return [f'D{i}' for i in range(days)]

def generate_hour_numbers():
    """Generate hour numbers (0-23)"""
    return list(range(24))

# Complete source inventory planning structure with new schema
SOURCE_INVENTORY_PLANNING = {
    'metadata': {
        'data_type': 'source_inventory_planning',
        'granularity': 'hourly_by_day',
        'coverage_period_days': 7,
        'total_sources': len(BREWERY_SOURCES) + len(DC_SOURCES),
        'brewery_sources': len(BREWERY_SOURCES),
        'dc_sources': len(DC_SOURCES),
        'skus_tracked': len(PRODUCT_SKUS),
        'last_updated': '2025-09-27T08:00:00Z',
        'day_format': 'D0=today, D1=tomorrow, etc.',
        'hour_format': '0-23 (24-hour format)'
    },
    'inventory_data': SOURCE_INVENTORY_DATA,
    'data_schema': {
        'required_fields': [
            'source',            # Primary source identifier (main field)
            'source_id',         # Source facility identifier (legacy/compatibility)
            'source_name',       # Human readable source name
            'source_type',       # 'brewery' or 'distribution_center'
            'sku',              # Specific product SKU
            'day_number',       # D0, D1, D2, etc.
            'hour_number',      # 0-23
            'beginning_inventory', # Inventory at start of hour
            'receipts',         # Inbound quantity (DCs only)
            'production_qty',   # Production quantity (breweries only)
            'inventory'         # Total available inventory
        ],
        'optional_fields': [
            'timestamp',         # ISO timestamp
            'capacity_utilization', # For breweries
            'packaging_line_status', # For breweries
            'storage_utilization',   # For DCs
            'dock_utilization',     # For DCs
            'primary_supplier'      # For DCs
        ],
        'business_rules': {
            'brewery_receipts': 'Always 0 for breweries',
            'dc_production': 'Always 0 for distribution centers',
            'inventory_calculation': 'beginning_inventory + receipts + production_qty',
            'day_numbering': 'D0 = current day, increments daily',
            'hour_numbering': '24-hour format, 0 = midnight'
        }
    },
    'day_numbers': generate_day_numbers(),
    'hour_numbers': generate_hour_numbers(),
    'product_skus': PRODUCT_SKUS,
    'brewery_sources': BREWERY_SOURCES,
    'dc_sources': DC_SOURCES
}

# Export data for API usage
HOURLY_SOURCE_DATA = SOURCE_INVENTORY_PLANNING

# Additional utility functions for data access
def get_inventory_by_source(source_id):
    """Get all inventory records for a specific source"""
    return [record for record in SOURCE_INVENTORY_DATA if record['source_id'] == source_id]

def get_inventory_by_sku(sku):
    """Get all inventory records for a specific SKU"""
    return [record for record in SOURCE_INVENTORY_DATA if record['sku'] == sku]

def get_inventory_by_day(day_number):
    """Get all inventory records for a specific day"""
    return [record for record in SOURCE_INVENTORY_DATA if record['day_number'] == day_number]

def get_brewery_production(source_id, sku, day_number):
    """Get production data for a brewery, SKU, and day"""
    return [record for record in SOURCE_INVENTORY_DATA 
            if (record['source_id'] == source_id and 
                record['sku'] == sku and 
                record['day_number'] == day_number and 
                record['source_type'] == 'brewery')]

def get_dc_receipts(source_id, sku, day_number):
    """Get receipt data for a DC, SKU, and day"""
    return [record for record in SOURCE_INVENTORY_DATA 
            if (record['source_id'] == source_id and 
                record['sku'] == sku and 
                record['day_number'] == day_number and 
                record['source_type'] == 'distribution_center')]