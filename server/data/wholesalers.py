# SAL Wholesaler Partners - Comprehensive network matching AB InBev scale
# 300+ wholesaler partners across North America

import random

# Generate comprehensive wholesaler network
def generate_wholesaler_data():
    """Generate 300+ realistic wholesaler partners"""
    
    # Major wholesaler companies (based on real distributors)
    major_companies = [
        'Republic National Distributing Company',
        'Southern Glazers Wine & Spirits',
        'Breakthru Beverage Group', 
        'RNDC',
        'Wirtz Beverage Group',
        'Johnson Brothers',
        'Republic Beverage Company',
        'Glazer\'s Beer & Beverage',
        'Beverage Distributors Company',
        'Premium Beverage Group',
        'Sysco Corporation',
        'US Foods',
        'Performance Food Group',
        'McLane Company',
        'KeHE Distributors'
    ]
    
    # City-state pairs with realistic market data
    markets = [
        # Major Metropolitan Areas
        ('New York', 'NY', 2.1, 'Northeast'), ('Los Angeles', 'CA', 1.9, 'West'),
        ('Chicago', 'IL', 1.7, 'Midwest'), ('Houston', 'TX', 1.6, 'Southwest'),
        ('Phoenix', 'AZ', 1.4, 'Southwest'), ('Philadelphia', 'PA', 1.3, 'Northeast'),
        ('San Antonio', 'TX', 1.2, 'Southwest'), ('San Diego', 'CA', 1.1, 'West'),
        ('Dallas', 'TX', 1.8, 'Southwest'), ('San Jose', 'CA', 0.9, 'West'),
        ('Austin', 'TX', 0.8, 'Southwest'), ('Jacksonville', 'FL', 0.8, 'Southeast'),
        ('Fort Worth', 'TX', 0.7, 'Southwest'), ('Columbus', 'OH', 0.7, 'Midwest'),
        ('Charlotte', 'NC', 0.7, 'Southeast'), ('San Francisco', 'CA', 0.8, 'West'),
        ('Indianapolis', 'IN', 0.6, 'Midwest'), ('Seattle', 'WA', 0.6, 'Northwest'),
        ('Denver', 'CO', 0.6, 'West'), ('Boston', 'MA', 0.6, 'Northeast'),
        ('El Paso', 'TX', 0.5, 'Southwest'), ('Detroit', 'MI', 0.5, 'Midwest'),
        ('Nashville', 'TN', 0.5, 'Southeast'), ('Portland', 'OR', 0.5, 'Northwest'),
        ('Memphis', 'TN', 0.4, 'Southeast'), ('Oklahoma City', 'OK', 0.4, 'Southwest'),
        ('Las Vegas', 'NV', 0.5, 'West'), ('Louisville', 'KY', 0.4, 'Southeast'),
        ('Baltimore', 'MD', 0.4, 'Northeast'), ('Milwaukee', 'WI', 0.4, 'Midwest'),
        ('Albuquerque', 'NM', 0.3, 'Southwest'), ('Tucson', 'AZ', 0.3, 'Southwest'),
        ('Fresno', 'CA', 0.3, 'West'), ('Sacramento', 'CA', 0.3, 'West'),
        ('Kansas City', 'MO', 0.4, 'Midwest'), ('Mesa', 'AZ', 0.3, 'Southwest'),
        ('Atlanta', 'GA', 1.2, 'Southeast'), ('Virginia Beach', 'VA', 0.3, 'Southeast'),
        ('Omaha', 'NE', 0.3, 'Midwest'), ('Colorado Springs', 'CO', 0.3, 'West'),
        ('Raleigh', 'NC', 0.3, 'Southeast'), ('Miami', 'FL', 1.0, 'Southeast'),
        ('Long Beach', 'CA', 0.3, 'West'), ('Minneapolis', 'MN', 0.4, 'Midwest'),
        ('Oakland', 'CA', 0.3, 'West'), ('Tampa', 'FL', 0.3, 'Southeast'),
        ('Tulsa', 'OK', 0.3, 'Southwest'), ('Wichita', 'KS', 0.2, 'Midwest'),
        ('New Orleans', 'LA', 0.2, 'Southeast'), ('Arlington', 'TX', 0.2, 'Southwest'),
        ('Cleveland', 'OH', 0.2, 'Midwest'), ('Bakersfield', 'CA', 0.2, 'West'),
        ('Tampa', 'FL', 0.3, 'Southeast'), ('Honolulu', 'HI', 0.2, 'West'),
        ('Anaheim', 'CA', 0.2, 'West'), ('Santa Ana', 'CA', 0.2, 'West'),
        ('St. Louis', 'MO', 0.2, 'Midwest'), ('Riverside', 'CA', 0.2, 'West'),
        ('Corpus Christi', 'TX', 0.2, 'Southwest'), ('Pittsburgh', 'PA', 0.2, 'Northeast'),
        ('Lexington', 'KY', 0.2, 'Southeast'), ('Anchorage', 'AK', 0.1, 'Northwest'),
        ('Stockton', 'CA', 0.2, 'West'), ('Cincinnati', 'OH', 0.2, 'Midwest'),
        ('St. Paul', 'MN', 0.2, 'Midwest'), ('Toledo', 'OH', 0.1, 'Midwest'),
        ('Greensboro', 'NC', 0.1, 'Southeast'), ('Newark', 'NJ', 0.1, 'Northeast'),
        ('Buffalo', 'NY', 0.1, 'Northeast'), ('Plano', 'TX', 0.1, 'Southwest'),
        ('Lincoln', 'NE', 0.1, 'Midwest'), ('Henderson', 'NV', 0.1, 'West'),
        ('Fort Wayne', 'IN', 0.1, 'Midwest'), ('Jersey City', 'NJ', 0.1, 'Northeast'),
        ('St. Petersburg', 'FL', 0.1, 'Southeast'), ('Chula Vista', 'CA', 0.1, 'West'),
        ('Orlando', 'FL', 0.4, 'Southeast'), ('Norfolk', 'VA', 0.1, 'Southeast'),
        ('Chandler', 'AZ', 0.1, 'Southwest'), ('Laredo', 'TX', 0.1, 'Southwest'),
        ('Madison', 'WI', 0.1, 'Midwest'), ('Durham', 'NC', 0.1, 'Southeast'),
        ('Lubbock', 'TX', 0.1, 'Southwest'), ('Winston-Salem', 'NC', 0.1, 'Southeast'),
        ('Garland', 'TX', 0.1, 'Southwest'), ('Glendale', 'AZ', 0.1, 'Southwest'),
        ('Hialeah', 'FL', 0.1, 'Southeast'), ('Reno', 'NV', 0.1, 'West'),
        ('Baton Rouge', 'LA', 0.1, 'Southeast'), ('Irvine', 'CA', 0.1, 'West'),
        ('Chesapeake', 'VA', 0.1, 'Southeast'), ('Irving', 'TX', 0.1, 'Southwest'),
        ('Scottsdale', 'AZ', 0.1, 'Southwest'), ('North Las Vegas', 'NV', 0.1, 'West'),
        ('Fremont', 'CA', 0.1, 'West'), ('Gilbert', 'AZ', 0.1, 'Southwest'),
        ('San Bernardino', 'CA', 0.1, 'West'), ('Boise', 'ID', 0.1, 'Northwest'),
        ('Birmingham', 'AL', 0.1, 'Southeast'), ('Spokane', 'WA', 0.1, 'Northwest'),
        ('Rochester', 'NY', 0.1, 'Northeast'), ('Des Moines', 'IA', 0.1, 'Midwest'),
        ('Modesto', 'CA', 0.1, 'West'), ('Fayetteville', 'NC', 0.1, 'Southeast'),
        ('Tacoma', 'WA', 0.1, 'Northwest'), ('Oxnard', 'CA', 0.1, 'West'),
        ('Fontana', 'CA', 0.1, 'West'), ('Columbus', 'GA', 0.1, 'Southeast'),
        ('Montgomery', 'AL', 0.1, 'Southeast'), ('Moreno Valley', 'CA', 0.1, 'West'),
        ('Shreveport', 'LA', 0.1, 'Southeast'), ('Aurora', 'CO', 0.1, 'West'),
        ('Yonkers', 'NY', 0.1, 'Northeast'), ('Akron', 'OH', 0.1, 'Midwest'),
        ('Huntington Beach', 'CA', 0.1, 'West'), ('Little Rock', 'AR', 0.1, 'Southwest'),
        ('Augusta', 'GA', 0.1, 'Southeast'), ('Amarillo', 'TX', 0.1, 'Southwest'),
        ('Glendale', 'CA', 0.1, 'West'), ('Mobile', 'AL', 0.1, 'Southeast'),
        ('Grand Rapids', 'MI', 0.1, 'Midwest'), ('Salt Lake City', 'UT', 0.1, 'West'),
        ('Tallahassee', 'FL', 0.1, 'Southeast'), ('Huntsville', 'AL', 0.1, 'Southeast'),
        ('Grand Prairie', 'TX', 0.1, 'Southwest'), ('Knoxville', 'TN', 0.1, 'Southeast'),
        ('Worcester', 'MA', 0.1, 'Northeast'), ('Newport News', 'VA', 0.1, 'Southeast'),
        ('Brownsville', 'TX', 0.1, 'Southwest'), ('Overland Park', 'KS', 0.1, 'Midwest'),
        ('Santa Clarita', 'CA', 0.1, 'West'), ('Providence', 'RI', 0.1, 'Northeast'),
        ('Garden Grove', 'CA', 0.1, 'West'), ('Chattanooga', 'TN', 0.1, 'Southeast'),
        ('Oceanside', 'CA', 0.1, 'West'), ('Jackson', 'MS', 0.1, 'Southeast'),
        ('Fort Lauderdale', 'FL', 0.1, 'Southeast'), ('Santa Rosa', 'CA', 0.1, 'West'),
        ('Rancho Cucamonga', 'CA', 0.1, 'West'), ('Port St. Lucie', 'FL', 0.1, 'Southeast'),
        ('Tempe', 'AZ', 0.1, 'Southwest'), ('Ontario', 'CA', 0.1, 'West'),
        ('Vancouver', 'WA', 0.1, 'Northwest'), ('Cape Coral', 'FL', 0.1, 'Southeast'),
        ('Sioux Falls', 'SD', 0.1, 'Midwest'), ('Springfield', 'MO', 0.1, 'Midwest'),
        ('Peoria', 'AZ', 0.1, 'Southwest'), ('Pembroke Pines', 'FL', 0.1, 'Southeast'),
        ('Elk Grove', 'CA', 0.1, 'West'), ('Salem', 'OR', 0.1, 'Northwest'),
        ('Lancaster', 'CA', 0.1, 'West'), ('Corona', 'CA', 0.1, 'West'),
        ('Eugene', 'OR', 0.1, 'Northwest'), ('Palmdale', 'CA', 0.1, 'West'),
        ('Salinas', 'CA', 0.1, 'West'), ('Springfield', 'MA', 0.1, 'Northeast'),
        ('Pasadena', 'TX', 0.1, 'Southwest'), ('Fort Collins', 'CO', 0.1, 'West'),
        ('Hayward', 'CA', 0.1, 'West'), ('Pomona', 'CA', 0.1, 'West'),
        ('Cary', 'NC', 0.1, 'Southeast'), ('Rockford', 'IL', 0.1, 'Midwest'),
        ('Alexandria', 'VA', 0.1, 'Southeast'), ('Escondido', 'CA', 0.1, 'West'),
        ('McKinney', 'TX', 0.1, 'Southwest'), ('Kansas City', 'KS', 0.1, 'Midwest'),
        ('Joliet', 'IL', 0.1, 'Midwest'), ('Sunnyvale', 'CA', 0.1, 'West'),
        ('Torrance', 'CA', 0.1, 'West'), ('Bridgeport', 'CT', 0.1, 'Northeast'),
        ('Lakewood', 'CO', 0.1, 'West'), ('Hollywood', 'FL', 0.1, 'Southeast'),
        ('Paterson', 'NJ', 0.1, 'Northeast'), ('Naperville', 'IL', 0.1, 'Midwest'),
        ('Syracuse', 'NY', 0.1, 'Northeast'), ('Mesquite', 'TX', 0.1, 'Southwest'),
        ('Dayton', 'OH', 0.1, 'Midwest'), ('Savannah', 'GA', 0.1, 'Southeast'),
        ('Clarksville', 'TN', 0.1, 'Southeast'), ('Orange', 'CA', 0.1, 'West'),
        ('Pasadena', 'CA', 0.1, 'West'), ('Fullerton', 'CA', 0.1, 'West'),
        ('Killeen', 'TX', 0.1, 'Southwest'), ('Frisco', 'TX', 0.1, 'Southwest'),
        ('Hampton', 'VA', 0.1, 'Southeast'), ('McAllen', 'TX', 0.1, 'Southwest'),
        ('Warren', 'MI', 0.1, 'Midwest'), ('Bellevue', 'WA', 0.1, 'Northwest'),
        ('West Valley City', 'UT', 0.1, 'West'), ('Columbia', 'MO', 0.1, 'Midwest'),
        ('Olathe', 'KS', 0.1, 'Midwest'), ('Sterling Heights', 'MI', 0.1, 'Midwest'),
        ('New Haven', 'CT', 0.1, 'Northeast'), ('Miramar', 'FL', 0.1, 'Southeast'),
        ('Waco', 'TX', 0.1, 'Southwest'), ('Thousand Oaks', 'CA', 0.1, 'West'),
        ('Cedar Rapids', 'IA', 0.1, 'Midwest'), ('Charleston', 'SC', 0.1, 'Southeast'),
        ('Visalia', 'CA', 0.1, 'West'), ('Topeka', 'KS', 0.1, 'Midwest'),
        ('Elizabeth', 'NJ', 0.1, 'Northeast'), ('Gainesville', 'FL', 0.1, 'Southeast'),
        ('Thornton', 'CO', 0.1, 'West'), ('Roseville', 'CA', 0.1, 'West'),
        ('Carrollton', 'TX', 0.1, 'Southwest'), ('Coral Springs', 'FL', 0.1, 'Southeast'),
        ('Stamford', 'CT', 0.1, 'Northeast'), ('Simi Valley', 'CA', 0.1, 'West'),
        ('Concord', 'CA', 0.1, 'West'), ('Hartford', 'CT', 0.1, 'Northeast'),
        ('Kent', 'WA', 0.1, 'Northwest'), ('Lafayette', 'LA', 0.1, 'Southeast'),
        ('Midland', 'TX', 0.1, 'Southwest'), ('Surprise', 'AZ', 0.1, 'Southwest'),
        ('Denton', 'TX', 0.1, 'Southwest'), ('Victorville', 'CA', 0.1, 'West'),
        ('Evansville', 'IN', 0.1, 'Midwest'), ('Santa Clara', 'CA', 0.1, 'West'),
        ('Abilene', 'TX', 0.1, 'Southwest'), ('Athens', 'GA', 0.1, 'Southeast'),
        ('Vallejo', 'CA', 0.1, 'West'), ('Allentown', 'PA', 0.1, 'Northeast'),
        ('Norman', 'OK', 0.1, 'Southwest'), ('Beaumont', 'TX', 0.1, 'Southwest'),
        ('Independence', 'MO', 0.1, 'Midwest'), ('Murfreesboro', 'TN', 0.1, 'Southeast'),
        ('Ann Arbor', 'MI', 0.1, 'Midwest'), ('Fargo', 'ND', 0.1, 'Midwest'),
        ('Temecula', 'CA', 0.1, 'West'), ('Columbia', 'SC', 0.1, 'Southeast'),
        ('Round Rock', 'TX', 0.1, 'Southwest'), ('Wilmington', 'NC', 0.1, 'Southeast'),
        ('Ventura', 'CA', 0.1, 'West'), ('Wayne', 'MI', 0.1, 'Midwest'),
        ('West Jordan', 'UT', 0.1, 'West'), ('Provo', 'UT', 0.1, 'West'),
        ('Pompano Beach', 'FL', 0.1, 'Southeast'), ('Dearborn', 'MI', 0.1, 'Midwest'),
        ('Costa Mesa', 'CA', 0.1, 'West'), ('Miami Gardens', 'FL', 0.1, 'Southeast'),
        ('Westminster', 'CO', 0.1, 'West'), ('Elgin', 'IL', 0.1, 'Midwest'),
        ('Pearland', 'TX', 0.1, 'Southwest'), ('Clearwater', 'FL', 0.1, 'Southeast'),
        ('Arvada', 'CO', 0.1, 'West'), ('Pueblo', 'CO', 0.1, 'West'),
        ('Lansing', 'MI', 0.1, 'Midwest'), ('Sugar Land', 'TX', 0.1, 'Southwest'),
    ]
    
    wholesalers = []
    wholesaler_id = 1
    
    # Generate major regional wholesalers (50-100 large distributors)
    for i in range(85):
        city, state, market_size, region = random.choice(markets)
        company = random.choice(major_companies)
        
        # Large regional distributors
        base_volume = int(market_size * random.uniform(8, 25) * 1000000)  # 8-25M cases based on market
        
        wholesalers.append({
            'wholesaler_id': f'WH{wholesaler_id:03d}',
            'company_name': f'{company} - {city}',
            'location': {
                'city': city,
                'state': state,
                'coordinates': generate_coordinates(city, state),
                'region': region
            },
            'annual_volume_cases': base_volume,
            'distributor_type': 'regional_major',
            'market_coverage': 'multi_state' if market_size > 1.0 else 'state_wide',
            'customer_segments': ['on_premise', 'off_premise', 'convenience', 'grocery'],
            'fleet_size_trucks': int(base_volume / 150000),  # Trucks based on volume
            'warehouse_facilities': max(1, int(base_volume / 5000000)),
            'territory_population': int(market_size * 1000000)
        })
        wholesaler_id += 1
    
    # Generate medium market distributors (100-150 medium distributors)  
    for i in range(125):
        city, state, market_size, region = random.choice(markets)
        company = random.choice(major_companies[:10])  # Stick to major companies
        
        # Medium market distributors
        base_volume = int(market_size * random.uniform(2, 8) * 1000000)  # 2-8M cases
        
        wholesalers.append({
            'wholesaler_id': f'WH{wholesaler_id:03d}',
            'company_name': f'{company} - {city} Metro',
            'location': {
                'city': city,
                'state': state,
                'coordinates': generate_coordinates(city, state),
                'region': region
            },
            'annual_volume_cases': base_volume,
            'distributor_type': 'market_medium',
            'market_coverage': 'metro_area',
            'customer_segments': ['off_premise', 'convenience', 'restaurants'],
            'fleet_size_trucks': int(base_volume / 180000),
            'warehouse_facilities': max(1, int(base_volume / 8000000)),
            'territory_population': int(market_size * 800000)
        })
        wholesaler_id += 1
        
    # Generate local/independent distributors (150+ smaller distributors)
    for i in range(180):
        city, state, market_size, region = random.choice(markets)
        
        # Create variety of independent distributor names
        independent_names = [
            f'{city} Beverage Company',
            f'{state} Premium Distributors',
            f'{city} Beer & Wine',
            f'Metro {city} Beverages',
            f'{city} Distribution Services',
            f'{region} Beverage Partners',
            f'{city} Wholesale Liquors',
            f'Premium {city} Distributors',
            f'{city} Beer Distributors Inc',
            f'{state} Beverage Solutions'
        ]
        
        company = random.choice(independent_names)
        
        # Smaller local distributors
        base_volume = int(market_size * random.uniform(0.5, 3) * 1000000)  # 0.5-3M cases
        
        wholesalers.append({
            'wholesaler_id': f'WH{wholesaler_id:03d}',
            'company_name': company,
            'location': {
                'city': city,
                'state': state,
                'coordinates': generate_coordinates(city, state),
                'region': region
            },
            'annual_volume_cases': base_volume,
            'distributor_type': 'local_independent',
            'market_coverage': 'local',
            'customer_segments': random.choice([
                ['off_premise', 'convenience'],
                ['restaurants', 'bars'],
                ['grocery', 'retail'],
                ['specialty', 'craft']
            ]),
            'fleet_size_trucks': max(1, int(base_volume / 200000)),
            'warehouse_facilities': 1,
            'territory_population': int(market_size * 600000)
        })
        wholesaler_id += 1
    
    return wholesalers

def generate_coordinates(city, state):
    """Generate realistic coordinates for cities (simplified)"""
    # This is a simplified mapping - in reality you'd use a geocoding service
    coord_map = {
        ('New York', 'NY'): (40.7128, -74.0060),
        ('Los Angeles', 'CA'): (34.0522, -118.2437),
        ('Chicago', 'IL'): (41.8781, -87.6298),
        ('Houston', 'TX'): (29.7604, -95.3698),
        ('Phoenix', 'AZ'): (33.4484, -112.0740),
        ('Philadelphia', 'PA'): (39.9526, -75.1652),
        ('San Antonio', 'TX'): (29.4241, -98.4936),
        ('San Diego', 'CA'): (32.7157, -117.1611),
        ('Dallas', 'TX'): (32.7767, -96.7970),
        ('San Jose', 'CA'): (37.3382, -121.8863),
        ('Austin', 'TX'): (30.2672, -97.7431),
        ('Jacksonville', 'FL'): (30.3322, -81.6557),
        ('Fort Worth', 'TX'): (32.7555, -97.3308),
        ('Columbus', 'OH'): (39.9612, -82.9988),
        ('Charlotte', 'NC'): (35.2271, -80.8431),
        ('San Francisco', 'CA'): (37.7749, -122.4194),
        ('Indianapolis', 'IN'): (39.7684, -86.1581),
        ('Seattle', 'WA'): (47.6062, -122.3321),
        ('Denver', 'CO'): (39.7392, -104.9903),
        ('Boston', 'MA'): (42.3601, -71.0589),
        ('Atlanta', 'GA'): (33.7490, -84.3880),
        ('Miami', 'FL'): (25.7617, -80.1918),
        ('Detroit', 'MI'): (42.3314, -83.0458),
        ('Nashville', 'TN'): (36.1627, -86.7816),
        ('Portland', 'OR'): (45.5152, -122.6784),
        ('Las Vegas', 'NV'): (36.1699, -115.1398),
        ('Memphis', 'TN'): (35.1495, -90.0490),
        ('Louisville', 'KY'): (38.2527, -85.7585),
        ('Baltimore', 'MD'): (39.2904, -76.6122),
        ('Milwaukee', 'WI'): (43.0389, -87.9065),
        ('Oklahoma City', 'OK'): (35.4676, -97.5164),
        # Add more as needed - for others, generate approximate coordinates
    }
    
    if (city, state) in coord_map:
        return {'latitude': coord_map[(city, state)][0], 'longitude': coord_map[(city, state)][1]}
    else:
        # Generate approximate coordinates based on state (simplified)
        state_centers = {
            'AL': (32.3668, -86.7916), 'AK': (61.2181, -149.9003), 'AZ': (33.7293, -111.4312),
            'AR': (34.9513, -92.3809), 'CA': (36.1162, -119.6816), 'CO': (39.0598, -105.3111),
            'CT': (41.5978, -72.7555), 'DE': (39.3185, -75.5071), 'FL': (27.7663, -81.6868),
            'GA': (33.0406, -83.6431), 'HI': (21.0943, -157.4983), 'ID': (44.2405, -114.4788),
            'IL': (40.3495, -88.9861), 'IN': (39.8494, -86.2583), 'IA': (42.0115, -93.2105),
            'KS': (38.5266, -96.7265), 'KY': (37.6681, -84.6701), 'LA': (31.1695, -91.8678),
            'ME': (44.6939, -69.3819), 'MD': (39.0639, -76.8021), 'MA': (42.2352, -71.0275),
            'MI': (43.3266, -84.5361), 'MN': (45.7326, -93.9196), 'MS': (32.7673, -89.6812),
            'MO': (38.4561, -92.2884), 'MT': (47.0527, -110.2140), 'NE': (41.1254, -98.2681),
            'NV': (38.3135, -117.0554), 'NH': (43.4525, -71.5639), 'NJ': (40.3573, -74.4057),
            'NM': (34.8405, -106.2485), 'NY': (42.1657, -74.9481), 'NC': (35.6301, -79.8064),
            'ND': (47.5289, -99.7840), 'OH': (40.3888, -82.7649), 'OK': (35.5653, -96.9289),
            'OR': (44.5672, -122.1269), 'PA': (40.5908, -77.2098), 'RI': (41.6809, -71.5118),
            'SC': (33.8191, -80.9066), 'SD': (44.2998, -99.4388), 'TN': (35.7449, -86.7489),
            'TX': (31.0545, -97.5635), 'UT': (40.1135, -111.8535), 'VT': (44.0459, -72.7107),
            'VA': (37.7693, -78.2057), 'WA': (47.3809, -121.5811), 'WV': (38.4680, -80.9696),
            'WI': (44.2619, -89.6165), 'WY': (42.7475, -107.2085)
        }
        
        if state in state_centers:
            base_lat, base_lon = state_centers[state]
            # Add some randomness for different cities in same state
            lat_offset = random.uniform(-2, 2)
            lon_offset = random.uniform(-2, 2)
            return {
                'latitude': round(base_lat + lat_offset, 4),
                'longitude': round(base_lon + lon_offset, 4)
            }
        else:
            # Default to center of US
            return {'latitude': 39.8283, 'longitude': -98.5795}

# Generate the wholesaler data
WHOLESALERS = generate_wholesaler_data()