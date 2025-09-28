# SAL Distribution Centers - Comprehensive network matching AB InBev scale
# 50 distribution centers across North America

DISTRIBUTION_CENTERS = [
    # Primary Regional DCs (8 major facilities)
    {
        'dc_id': 'DC001',
        'dc_name': 'SAL Atlanta Regional DC',
        'location': {
            'city': 'Atlanta',
            'state': 'Georgia',
            'coordinates': {'latitude': 33.7490, 'longitude': -84.3880},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 45.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 38200000
    },
    {
        'dc_id': 'DC002',
        'dc_name': 'SAL Chicago Regional DC',
        'location': {
            'city': 'Chicago',
            'state': 'Illinois',
            'coordinates': {'latitude': 41.8781, 'longitude': -87.6298},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 52.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 44800000
    },
    {
        'dc_id': 'DC003',
        'dc_name': 'SAL Dallas Regional DC',
        'location': {
            'city': 'Dallas',
            'state': 'Texas',
            'coordinates': {'latitude': 32.7767, 'longitude': -96.7970},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 48.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 41500000
    },
    {
        'dc_id': 'DC004',
        'dc_name': 'SAL Los Angeles Regional DC',
        'location': {
            'city': 'Los Angeles',
            'state': 'California',
            'coordinates': {'latitude': 34.0522, 'longitude': -118.2437},
            'region': 'West'
        },
        'capacity_cases_millions': 42.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 36800000
    },
    {
        'dc_id': 'DC005',
        'dc_name': 'SAL Newark Regional DC',
        'location': {
            'city': 'Newark',
            'state': 'New Jersey',
            'coordinates': {'latitude': 40.7357, 'longitude': -74.1724},
            'region': 'Northeast'
        },
        'capacity_cases_millions': 55.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 48200000
    },
    {
        'dc_id': 'DC006',
        'dc_name': 'SAL Phoenix Regional DC',
        'location': {
            'city': 'Phoenix',
            'state': 'Arizona',
            'coordinates': {'latitude': 33.4484, 'longitude': -112.0740},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 38.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 32100000
    },
    {
        'dc_id': 'DC007',
        'dc_name': 'SAL Seattle Regional DC',
        'location': {
            'city': 'Seattle',
            'state': 'Washington',
            'coordinates': {'latitude': 47.6062, 'longitude': -122.3321},
            'region': 'Northwest'
        },
        'capacity_cases_millions': 35.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 28900000
    },
    {
        'dc_id': 'DC008',
        'dc_name': 'SAL Miami Regional DC',
        'location': {
            'city': 'Miami',
            'state': 'Florida',
            'coordinates': {'latitude': 25.7617, 'longitude': -80.1918},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 40.0,
        'facility_type': 'regional_hub',
        'annual_throughput_cases': 35600000
    },

    # Secondary Market DCs (20 medium facilities)
    {
        'dc_id': 'DC009',
        'dc_name': 'SAL Columbus Market DC',
        'location': {
            'city': 'Columbus',
            'state': 'Ohio',
            'coordinates': {'latitude': 39.9612, 'longitude': -82.9988},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 28.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 22400000
    },
    {
        'dc_id': 'DC010',
        'dc_name': 'SAL Minneapolis Market DC',
        'location': {
            'city': 'Minneapolis',
            'state': 'Minnesota',
            'coordinates': {'latitude': 44.9778, 'longitude': -93.2650},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 32.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 26800000
    },
    {
        'dc_id': 'DC011',
        'dc_name': 'SAL Kansas City Market DC',
        'location': {
            'city': 'Kansas City',
            'state': 'Missouri',
            'coordinates': {'latitude': 39.0997, 'longitude': -94.5786},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 25.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 21200000
    },
    {
        'dc_id': 'DC012',
        'dc_name': 'SAL Denver Market DC',
        'location': {
            'city': 'Denver',
            'state': 'Colorado',
            'coordinates': {'latitude': 39.7392, 'longitude': -104.9903},
            'region': 'West'
        },
        'capacity_cases_millions': 30.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 24600000
    },
    {
        'dc_id': 'DC013',
        'dc_name': 'SAL Portland Market DC',
        'location': {
            'city': 'Portland',
            'state': 'Oregon',
            'coordinates': {'latitude': 45.5152, 'longitude': -122.6784},
            'region': 'Northwest'
        },
        'capacity_cases_millions': 22.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 18900000
    },
    {
        'dc_id': 'DC014',
        'dc_name': 'SAL San Antonio Market DC',
        'location': {
            'city': 'San Antonio',
            'state': 'Texas',
            'coordinates': {'latitude': 29.4241, 'longitude': -98.4936},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 26.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 22800000
    },
    {
        'dc_id': 'DC015',
        'dc_name': 'SAL Charlotte Market DC',
        'location': {
            'city': 'Charlotte',
            'state': 'North Carolina',
            'coordinates': {'latitude': 35.2271, 'longitude': -80.8431},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 24.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 20100000
    },
    {
        'dc_id': 'DC016',
        'dc_name': 'SAL Nashville Market DC',
        'location': {
            'city': 'Nashville',
            'state': 'Tennessee',
            'coordinates': {'latitude': 36.1627, 'longitude': -86.7816},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 20.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 17500000
    },
    {
        'dc_id': 'DC017',
        'dc_name': 'SAL Buffalo Market DC',
        'location': {
            'city': 'Buffalo',
            'state': 'New York',
            'coordinates': {'latitude': 42.8864, 'longitude': -78.8784},
            'region': 'Northeast'
        },
        'capacity_cases_millions': 18.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 15200000
    },
    {
        'dc_id': 'DC018',
        'dc_name': 'SAL Boston Market DC',
        'location': {
            'city': 'Boston',
            'state': 'Massachusetts',
            'coordinates': {'latitude': 42.3601, 'longitude': -71.0589},
            'region': 'Northeast'
        },
        'capacity_cases_millions': 25.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 21800000
    },
    {
        'dc_id': 'DC019',
        'dc_name': 'SAL Orlando Market DC',
        'location': {
            'city': 'Orlando',
            'state': 'Florida',
            'coordinates': {'latitude': 28.5383, 'longitude': -81.3792},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 22.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 19400000
    },
    {
        'dc_id': 'DC020',
        'dc_name': 'SAL Sacramento Market DC',
        'location': {
            'city': 'Sacramento',
            'state': 'California',
            'coordinates': {'latitude': 38.5816, 'longitude': -121.4944},
            'region': 'West'
        },
        'capacity_cases_millions': 20.0,
        'facility_type': 'market_dc',
        'annual_throughput_cases': 17100000
    },

    # Metro Area DCs (22 smaller facilities)
    {
        'dc_id': 'DC021',
        'dc_name': 'SAL Detroit Metro DC',
        'location': {
            'city': 'Detroit',
            'state': 'Michigan',
            'coordinates': {'latitude': 42.3314, 'longitude': -83.0458},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 15.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 12800000
    },
    {
        'dc_id': 'DC022',
        'dc_name': 'SAL Indianapolis Metro DC',
        'location': {
            'city': 'Indianapolis',
            'state': 'Indiana',
            'coordinates': {'latitude': 39.7684, 'longitude': -86.1581},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 18.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 15600000
    },
    {
        'dc_id': 'DC023',
        'dc_name': 'SAL Louisville Metro DC',
        'location': {
            'city': 'Louisville',
            'state': 'Kentucky',
            'coordinates': {'latitude': 38.2527, 'longitude': -85.7585},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 12.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 10200000
    },
    {
        'dc_id': 'DC024',
        'dc_name': 'SAL Memphis Metro DC',
        'location': {
            'city': 'Memphis',
            'state': 'Tennessee',
            'coordinates': {'latitude': 35.1495, 'longitude': -90.0490},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 13.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 11100000
    },
    {
        'dc_id': 'DC025',
        'dc_name': 'SAL Houston Metro DC',
        'location': {
            'city': 'Houston',
            'state': 'Texas',
            'coordinates': {'latitude': 29.7604, 'longitude': -95.3698},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 19.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 16500000
    },
    {
        'dc_id': 'DC026',
        'dc_name': 'SAL Las Vegas Metro DC',
        'location': {
            'city': 'Las Vegas',
            'state': 'Nevada',
            'coordinates': {'latitude': 36.1699, 'longitude': -115.1398},
            'region': 'West'
        },
        'capacity_cases_millions': 15.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 13200000
    },
    {
        'dc_id': 'DC027',
        'dc_name': 'SAL San Diego Metro DC',
        'location': {
            'city': 'San Diego',
            'state': 'California',
            'coordinates': {'latitude': 32.7157, 'longitude': -117.1611},
            'region': 'West'
        },
        'capacity_cases_millions': 13.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 11400000
    },
    {
        'dc_id': 'DC028',
        'dc_name': 'SAL Pittsburgh Metro DC',
        'location': {
            'city': 'Pittsburgh',
            'state': 'Pennsylvania',
            'coordinates': {'latitude': 40.4406, 'longitude': -79.9959},
            'region': 'Northeast'
        },
        'capacity_cases_millions': 14.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 11900000
    },
    {
        'dc_id': 'DC029',
        'dc_name': 'SAL Baltimore Metro DC',
        'location': {
            'city': 'Baltimore',
            'state': 'Maryland',
            'coordinates': {'latitude': 39.2904, 'longitude': -76.6122},
            'region': 'Northeast'
        },
        'capacity_cases_millions': 17.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 14800000
    },
    {
        'dc_id': 'DC030',
        'dc_name': 'SAL Jacksonville Metro DC',
        'location': {
            'city': 'Jacksonville',
            'state': 'Florida',
            'coordinates': {'latitude': 30.3322, 'longitude': -81.6557},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 14.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 12100000
    },
    {
        'dc_id': 'DC031',
        'dc_name': 'SAL Tampa Metro DC',
        'location': {
            'city': 'Tampa',
            'state': 'Florida',
            'coordinates': {'latitude': 27.9506, 'longitude': -82.4572},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 11.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 9700000
    },
    {
        'dc_id': 'DC032',
        'dc_name': 'SAL Richmond Metro DC',
        'location': {
            'city': 'Richmond',
            'state': 'Virginia',
            'coordinates': {'latitude': 37.5407, 'longitude': -77.4360},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 12.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 10600000
    },
    {
        'dc_id': 'DC033',
        'dc_name': 'SAL Oklahoma City Metro DC',
        'location': {
            'city': 'Oklahoma City',
            'state': 'Oklahoma',
            'coordinates': {'latitude': 35.4676, 'longitude': -97.5164},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 14.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 12200000
    },
    {
        'dc_id': 'DC034',
        'dc_name': 'SAL Phoenix Metro DC',
        'location': {
            'city': 'Phoenix',
            'state': 'Arizona',
            'coordinates': {'latitude': 33.4484, 'longitude': -112.0740},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 16.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 14200000
    },
    {
        'dc_id': 'DC035',
        'dc_name': 'SAL Salt Lake City Metro DC',
        'location': {
            'city': 'Salt Lake City',
            'state': 'Utah',
            'coordinates': {'latitude': 40.7608, 'longitude': -111.8910},
            'region': 'West'
        },
        'capacity_cases_millions': 11.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 9500000
    },
    {
        'dc_id': 'DC036',
        'dc_name': 'SAL Milwaukee Metro DC',
        'location': {
            'city': 'Milwaukee',
            'state': 'Wisconsin',
            'coordinates': {'latitude': 43.0389, 'longitude': -87.9065},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 16.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 13400000
    },
    {
        'dc_id': 'DC037',
        'dc_name': 'SAL Birmingham Metro DC',
        'location': {
            'city': 'Birmingham',
            'state': 'Alabama',
            'coordinates': {'latitude': 33.5186, 'longitude': -86.8104},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 11.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 9400000
    },
    {
        'dc_id': 'DC038',
        'dc_name': 'SAL New Orleans Metro DC',
        'location': {
            'city': 'New Orleans',
            'state': 'Louisiana',
            'coordinates': {'latitude': 29.9511, 'longitude': -90.0715},
            'region': 'Southeast'
        },
        'capacity_cases_millions': 10.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 8600000
    },
    {
        'dc_id': 'DC039',
        'dc_name': 'SAL Austin Metro DC',
        'location': {
            'city': 'Austin',
            'state': 'Texas',
            'coordinates': {'latitude': 30.2672, 'longitude': -97.7431},
            'region': 'Southwest'
        },
        'capacity_cases_millions': 12.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 10800000
    },
    {
        'dc_id': 'DC040',
        'dc_name': 'SAL Des Moines Metro DC',
        'location': {
            'city': 'Des Moines',
            'state': 'Iowa',
            'coordinates': {'latitude': 41.5868, 'longitude': -93.6250},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 9.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 7900000
    },
    {
        'dc_id': 'DC041',
        'dc_name': 'SAL Omaha Metro DC',
        'location': {
            'city': 'Omaha',
            'state': 'Nebraska',
            'coordinates': {'latitude': 41.2565, 'longitude': -95.9345},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 8.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 6800000
    },
    {
        'dc_id': 'DC042',
        'dc_name': 'SAL Wichita Metro DC',
        'location': {
            'city': 'Wichita',
            'state': 'Kansas',
            'coordinates': {'latitude': 37.6872, 'longitude': -97.3301},
            'region': 'Midwest'
        },
        'capacity_cases_millions': 7.0,
        'facility_type': 'metro_dc',
        'annual_throughput_cases': 6200000
    }
]