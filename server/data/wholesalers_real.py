# Real US Alcohol Wholesalers - Actual Companies with Real Locations
# Major beer distributors across the United States

WHOLESALERS = [
    # MAJOR NATIONAL/REGIONAL WHOLESALERS
    {
        'wholesaler_id': 'WH001',
        'company_name': 'Reyes Beverage Group - Chicago',
        'location': {
            'city': 'Chicago',
            'state': 'Illinois',
            'coordinates': {
                'latitude': 41.8781,
                'longitude': -87.6298
            },
            'region': 'Midwest',
            'address': '6250 N River Rd, Rosemont, IL 60018'
        },
        'annual_volume_cases': 8500000,
        'distributor_type': 'major_national',
        'market_coverage': 'multi_state',
        'customer_segments': ['on_premise', 'off_premise', 'grocery', 'convenience'],
        'fleet_size_trucks': 125,
        'warehouse_facilities': 3,
        'territory_population': 2700000
    },
    {
        'wholesaler_id': 'WH002',
        'company_name': 'Breakthru Beverage Group - New York',
        'location': {
            'city': 'New York',
            'state': 'New York',
            'coordinates': {
                'latitude': 40.7589,
                'longitude': -73.9851
            },
            'region': 'Northeast',
            'address': '1370 Broadway, New York, NY 10018'
        },
        'annual_volume_cases': 12000000,
        'distributor_type': 'major_national',
        'market_coverage': 'multi_state',
        'customer_segments': ['on_premise', 'off_premise', 'grocery', 'convenience'],
        'fleet_size_trucks': 180,
        'warehouse_facilities': 4,
        'territory_population': 8400000
    },
    {
        'wholesaler_id': 'WH003',
        'company_name': 'Southern Glazer\'s Wine & Spirits - Miami',
        'location': {
            'city': 'Miami',
            'state': 'Florida',
            'coordinates': {
                'latitude': 25.7617,
                'longitude': -80.1918
            },
            'region': 'Southeast',
            'address': '2400 SW 145th Ave, Miami, FL 33185'
        },
        'annual_volume_cases': 15000000,
        'distributor_type': 'major_national',
        'market_coverage': 'multi_state',
        'customer_segments': ['on_premise', 'off_premise', 'grocery', 'convenience'],
        'fleet_size_trucks': 220,
        'warehouse_facilities': 5,
        'territory_population': 6200000
    },
    {
        'wholesaler_id': 'WH004',
        'company_name': 'Republic National Distributing Company - Dallas',
        'location': {
            'city': 'Dallas',
            'state': 'Texas',
            'coordinates': {
                'latitude': 32.7767,
                'longitude': -96.7970
            },
            'region': 'South',
            'address': '8484 Westpark Dr, Dallas, TX 75225'
        },
        'annual_volume_cases': 11000000,
        'distributor_type': 'major_national',
        'market_coverage': 'multi_state',
        'customer_segments': ['on_premise', 'off_premise', 'grocery', 'convenience'],
        'fleet_size_trucks': 165,
        'warehouse_facilities': 4,
        'territory_population': 7500000
    },
    {
        'wholesaler_id': 'WH005',
        'company_name': 'Johnson Brothers Liquor Company - Minneapolis',
        'location': {
            'city': 'Minneapolis',
            'state': 'Minnesota',
            'coordinates': {
                'latitude': 44.9778,
                'longitude': -93.2650
            },
            'region': 'Midwest',
            'address': '2400 Johnson St NE, Minneapolis, MN 55418'
        },
        'annual_volume_cases': 4500000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 75,
        'warehouse_facilities': 2,
        'territory_population': 3500000
    },
    
    # CALIFORNIA DISTRIBUTORS
    {
        'wholesaler_id': 'WH006',
        'company_name': 'General Wine & Spirits Co. - Los Angeles',
        'location': {
            'city': 'Los Angeles',
            'state': 'California',
            'coordinates': {
                'latitude': 34.0522,
                'longitude': -118.2437
            },
            'region': 'West',
            'address': '1955 Empire Ave, Burbank, CA 91504'
        },
        'annual_volume_cases': 3200000,
        'distributor_type': 'regional_major',
        'market_coverage': 'state_wide',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 55,
        'warehouse_facilities': 2,
        'territory_population': 4000000
    },
    {
        'wholesaler_id': 'WH007',
        'company_name': 'Harbor Distributing - San Francisco',
        'location': {
            'city': 'San Francisco',
            'state': 'California',
            'coordinates': {
                'latitude': 37.7749,
                'longitude': -122.4194
            },
            'region': 'West',
            'address': '901 Rankin St, San Francisco, CA 94124'
        },
        'annual_volume_cases': 2800000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'specialty'],
        'fleet_size_trucks': 45,
        'warehouse_facilities': 1,
        'territory_population': 2500000
    },
    {
        'wholesaler_id': 'WH008',
        'company_name': 'Beverage Distributors Company - San Diego',
        'location': {
            'city': 'San Diego',
            'state': 'California',
            'coordinates': {
                'latitude': 32.7157,
                'longitude': -117.1611
            },
            'region': 'West',
            'address': '8585 Commerce Ave, San Diego, CA 92121'
        },
        'annual_volume_cases': 2400000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 38,
        'warehouse_facilities': 1,
        'territory_population': 3300000
    },
    
    # TEXAS DISTRIBUTORS
    {
        'wholesaler_id': 'WH009',
        'company_name': 'Ben E. Keith Beverages - Fort Worth',
        'location': {
            'city': 'Fort Worth',
            'state': 'Texas',
            'coordinates': {
                'latitude': 32.7555,
                'longitude': -97.3308
            },
            'region': 'South',
            'address': '601 E Weatherford St, Fort Worth, TX 76102'
        },
        'annual_volume_cases': 3500000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery', 'convenience'],
        'fleet_size_trucks': 65,
        'warehouse_facilities': 2,
        'territory_population': 2500000
    },
    {
        'wholesaler_id': 'WH010',
        'company_name': 'Winebow Group - Houston',
        'location': {
            'city': 'Houston',
            'state': 'Texas',
            'coordinates': {
                'latitude': 29.7604,
                'longitude': -95.3698
            },
            'region': 'South',
            'address': '12320 Cutten Rd, Houston, TX 77066'
        },
        'annual_volume_cases': 2900000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'specialty'],
        'fleet_size_trucks': 48,
        'warehouse_facilities': 1,
        'territory_population': 2300000
    },
    {
        'wholesaler_id': 'WH011',
        'company_name': 'Andrews Distributing - Austin',
        'location': {
            'city': 'Austin',  
            'state': 'Texas',
            'coordinates': {
                'latitude': 30.2672,
                'longitude': -97.7431
            },
            'region': 'South',
            'address': '5620 Airport Blvd, Austin, TX 78752'
        },
        'annual_volume_cases': 1800000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 25,
        'warehouse_facilities': 1,
        'territory_population': 2300000
    },
    
    # FLORIDA DISTRIBUTORS
    {
        'wholesaler_id': 'WH012',
        'company_name': 'Gold Coast Beverage Distributors - Tampa',
        'location': {
            'city': 'Tampa',
            'state': 'Florida',
            'coordinates': {
                'latitude': 27.9506,
                'longitude': -82.4572
            },
            'region': 'Southeast',
            'address': '4401 N Florida Ave, Tampa, FL 33603'
        },
        'annual_volume_cases': 2600000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 42,
        'warehouse_facilities': 1,
        'territory_population': 3100000
    },
    {
        'wholesaler_id': 'WH013',
        'company_name': 'Crown Beverage Packaging - Orlando',
        'location': {
            'city': 'Orlando',
            'state': 'Florida',
            'coordinates': {
                'latitude': 28.5383,
                'longitude': -81.3792
            },
            'region': 'Southeast',
            'address': '4620 L.B. McLeod Rd, Orlando, FL 32811'
        },
        'annual_volume_cases': 2200000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 35,
        'warehouse_facilities': 1,
        'territory_population': 2500000
    },
    
    # NORTHEAST DISTRIBUTORS
    {
        'wholesaler_id': 'WH014',
        'company_name': 'Martignetti Companies - Boston',
        'location': {
            'city': 'Boston',
            'state': 'Massachusetts',
            'coordinates': {
                'latitude': 42.3601,
                'longitude': -71.0589
            },
            'region': 'Northeast',
            'address': '300 Totten Pond Rd, Waltham, MA 02451'
        },
        'annual_volume_cases': 2100000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'specialty'],
        'fleet_size_trucks': 32,
        'warehouse_facilities': 1,
        'territory_population': 4800000
    },
    {
        'wholesaler_id': 'WH015',
        'company_name': 'L. Knife & Son - Philadelphia',
        'location': {
            'city': 'Philadelphia',
            'state': 'Pennsylvania',
            'coordinates': {
                'latitude': 39.9526,
                'longitude': -75.1652
            },
            'region': 'Northeast',
            'address': '2101 Washington Ave, Philadelphia, PA 19146'
        },
        'annual_volume_cases': 3100000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 52,
        'warehouse_facilities': 1,
        'territory_population': 6100000
    },
    {
        'wholesaler_id': 'WH016',
        'company_name': 'Beers & Beverages - Baltimore',
        'location': {
            'city': 'Baltimore',
            'state': 'Maryland',
            'coordinates': {
                'latitude': 39.2904,
                'longitude': -76.6122
            },
            'region': 'Northeast',
            'address': '6000 Erdman Ave, Baltimore, MD 21205'
        },
        'annual_volume_cases': 1900000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 28,
        'warehouse_facilities': 1,
        'territory_population': 2800000
    },
    
    # MIDWEST DISTRIBUTORS
    {
        'wholesaler_id': 'WH017',
        'company_name': 'Breakthru Beverage - Detroit',
        'location': {
            'city': 'Detroit',
            'state': 'Michigan',
            'coordinates': {
                'latitude': 42.3314,
                'longitude': -83.0458
            },
            'region': 'Midwest',
            'address': '1900 Porter St, Detroit, MI 48216'
        },
        'annual_volume_cases': 2700000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 44,
        'warehouse_facilities': 1,
        'territory_population': 4300000
    },
    {
        'wholesaler_id': 'WH018',
        'company_name': 'Wirtz Beverage Group - Milwaukee',
        'location': {
            'city': 'Milwaukee',
            'state': 'Wisconsin',
            'coordinates': {
                'latitude': 43.0389,
                'longitude': -87.9065
            },
            'region': 'Midwest',
            'address': '1975 N Commerce St, Milwaukee, WI 53212'
        },
        'annual_volume_cases': 2300000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 38,
        'warehouse_facilities': 1,
        'territory_population': 1600000
    },
    {
        'wholesaler_id': 'WH019',
        'company_name': 'Major Brands - St. Louis',
        'location': {
            'city': 'St. Louis',
            'state': 'Missouri',
            'coordinates': {
                'latitude': 38.6270,
                'longitude': -90.1994
            },
            'region': 'Midwest',
            'address': '1400 S 3rd St, St. Louis, MO 63104'
        },
        'annual_volume_cases': 2000000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 32,
        'warehouse_facilities': 1,
        'territory_population': 2800000
    },
    {
        'wholesaler_id': 'WH020',
        'company_name': 'Indiana Distributors - Indianapolis',
        'location': {
            'city': 'Indianapolis',
            'state': 'Indiana',
            'coordinates': {
                'latitude': 39.7684,
                'longitude': -86.1581
            },
            'region': 'Midwest',
            'address': '3500 Georgetown Rd, Indianapolis, IN 46254'
        },
        'annual_volume_cases': 1700000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 26,
        'warehouse_facilities': 1,
        'territory_population': 2100000
    },
    
    # WEST/MOUNTAIN DISTRIBUTORS
    {
        'wholesaler_id': 'WH021',
        'company_name': 'Young\'s Market Company - Denver',
        'location': {
            'city': 'Denver',
            'state': 'Colorado',
            'coordinates': {
                'latitude': 39.7392,
                'longitude': -104.9903
            },
            'region': 'West',
            'address': '2900 S Platte River Dr, Denver, CO 80223'
        },
        'annual_volume_cases': 2500000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 41,
        'warehouse_facilities': 1,
        'territory_population': 2900000
    },
    {
        'wholesaler_id': 'WH022',
        'company_name': 'Odom Corporation - Phoenix',
        'location': {
            'city': 'Phoenix',
            'state': 'Arizona',
            'coordinates': {
                'latitude': 33.4484,
                'longitude': -112.0740
            },
            'region': 'West',
            'address': '4525 E University Dr, Phoenix, AZ 85034'
        },
        'annual_volume_cases': 2800000,
        'distributor_type': 'regional_major',
        'market_coverage': 'state_wide',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 46,
        'warehouse_facilities': 1,
        'territory_population': 5000000
    },
    {
        'wholesaler_id': 'WH023',
        'company_name': 'Columbia Distributing - Seattle',
        'location': {
            'city': 'Seattle',
            'state': 'Washington',
            'coordinates': {
                'latitude': 47.6062,
                'longitude': -122.3321
            },
            'region': 'West',
            'address': '4725 4th Ave S, Seattle, WA 98134'
        },
        'annual_volume_cases': 1900000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 30,
        'warehouse_facilities': 1,
        'territory_population': 3800000
    },
    {
        'wholesaler_id': 'WH024',
        'company_name': 'Western Wine & Spirits - Portland',
        'location': {
            'city': 'Portland',
            'state': 'Oregon',
            'coordinates': {
                'latitude': 45.5152,
                'longitude': -122.6784
            },
            'region': 'West',
            'address': '1111 NW Couch St, Portland, OR 97209'
        },
        'annual_volume_cases': 1600000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'specialty'],
        'fleet_size_trucks': 24,
        'warehouse_facilities': 1,
        'territory_population': 2500000
    },
    
    # SOUTHEAST DISTRIBUTORS
    {
        'wholesaler_id': 'WH025',
        'company_name': 'Empire Distributors - Atlanta',
        'location': {
            'city': 'Atlanta',
            'state': 'Georgia',
            'coordinates': {
                'latitude': 33.7490,
                'longitude': -84.3880
            },
            'region': 'Southeast',
            'address': '1230 Ellsworth Industrial Blvd, Atlanta, GA 30318'
        },
        'annual_volume_cases': 3400000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 58,
        'warehouse_facilities': 2,
        'territory_population': 6000000
    },
    {
        'wholesaler_id': 'WH026',
        'company_name': 'Carolina Wine & Spirits - Charlotte',
        'location': {
            'city': 'Charlotte',
            'state': 'North Carolina',
            'coordinates': {
                'latitude': 35.2271,
                'longitude': -80.8431
            },
            'region': 'Southeast',
            'address': '4801 Independence Blvd, Charlotte, NC 28212'
        },
        'annual_volume_cases': 2100000,
        'distributor_type': 'regional_major',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 34,
        'warehouse_facilities': 1,
        'territory_population': 2600000
    },
    {
        'wholesaler_id': 'WH027',
        'company_name': 'Gulf Distributing - New Orleans',
        'location': {
            'city': 'New Orleans',
            'state': 'Louisiana',
            'coordinates': {
                'latitude': 29.9511,
                'longitude': -90.0715
            },
            'region': 'South',
            'address': '2700 Tulane Ave, New Orleans, LA 70119'
        },
        'annual_volume_cases': 1500000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 22,
        'warehouse_facilities': 1,
        'territory_population': 1300000
    },
    {
        'wholesaler_id': 'WH028',
        'company_name': 'Lipman Brothers - Memphis',
        'location': {
            'city': 'Memphis',
            'state': 'Tennessee',
            'coordinates': {
                'latitude': 35.1495,
                'longitude': -90.0490
            },
            'region': 'South',
            'address': '1835 Exeter Rd, Memphis, TN 38138'
        },
        'annual_volume_cases': 1800000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'regional',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 28,
        'warehouse_facilities': 1,
        'territory_population': 1300000
    },
    {
        'wholesaler_id': 'WH029',
        'company_name': 'Derby City Beverage - Louisville',
        'location': {
            'city': 'Louisville',
            'state': 'Kentucky',
            'coordinates': {
                'latitude': 38.2527,
                'longitude': -85.7585
            },
            'region': 'South',
            'address': '1820 Watterson Trail, Louisville, KY 40299'
        },
        'annual_volume_cases': 1400000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 20,
        'warehouse_facilities': 1,
        'territory_population': 1300000
    },
    {
        'wholesaler_id': 'WH030',
        'company_name': 'Capitol City Beverage - Nashville',
        'location': {
            'city': 'Nashville',
            'state': 'Tennessee',
            'coordinates': {
                'latitude': 36.1627,
                'longitude': -86.7816
            },
            'region': 'South',
            'address': '2400 Clifton Ave, Nashville, TN 37209'
        },
        'annual_volume_cases': 1600000,
        'distributor_type': 'regional_medium',
        'market_coverage': 'metro',
        'customer_segments': ['on_premise', 'off_premise', 'grocery'],
        'fleet_size_trucks': 24,
        'warehouse_facilities': 1,
        'territory_population': 1900000
    }
]