# SAL Breweries - Based on AB InBev North American Operations
# Capacities in millions of barrels per year

BREWERIES = [
    {
        'brewery_id': 'SAL-STL',
        'brewery_name': 'SAL St. Louis Brewery',
        'location': {
            'city': 'St. Louis',
            'state': 'Missouri',
            'coordinates': {'latitude': 38.6270, 'longitude': -90.1994},
            'region': 'Midwest'
        },
        'annual_capacity_barrels': 12000000,
        'type': 'flagship',
        'established': 1852,
        'products': ['SAL Lager', 'SAL Light', 'Premium SAL'],
        'annual_production': 10800000
    },
    {
        'brewery_id': 'SAL-FTW',
        'brewery_name': 'SAL Fort Worth Brewery',
        'location': {
            'city': 'Fort Worth',
            'state': 'Texas',
            'coordinates': {'latitude': 32.7555, 'longitude': -97.3308},
            'region': 'Southwest'
        },
        'annual_capacity_barrels': 8500000,
        'type': 'major',
        'established': 1981,
        'products': ['SAL Lager', 'SAL Light', 'Michelob SAL'],
        'annual_production': 7200000
    },
    {
        'brewery_id': 'SAL-MER',
        'brewery_name': 'SAL Merrimack Brewery',
        'location': {
            'city': 'Merrimack',
            'state': 'New Hampshire',
            'coordinates': {'latitude': 42.8370, 'longitude': -71.4992},
            'region': 'Northeast'
        },
        'annual_capacity_barrels': 6000000,
        'type': 'regional',
        'established': 1970,
        'products': ['SAL Light', 'Seasonal SAL Brews'],
        'annual_production': 5100000
    },
    {
        'brewery_id': 'SAL-BAL',
        'brewery_name': 'SAL Baltimore Brewery',
        'location': {
            'city': 'Baltimore',
            'state': 'Maryland',
            'coordinates': {'latitude': 39.2904, 'longitude': -76.6122},
            'region': 'Northeast'
        },
        'annual_capacity_barrels': 7800000,
        'type': 'major',
        'established': 1887,
        'products': ['SAL Lager', 'National SAL', 'Premium SAL'],
        'annual_production': 6900000
    },
    {
        'brewery_id': 'SAL-LA',
        'brewery_name': 'SAL Van Nuys Brewery',
        'location': {
            'city': 'Van Nuys',
            'state': 'California',
            'coordinates': {'latitude': 34.2239, 'longitude': -118.4896},
            'region': 'West'
        },
        'annual_capacity_barrels': 9200000,
        'type': 'major',
        'established': 1954,
        'products': ['SAL Lager', 'SAL Light', 'West Coast SAL'],
        'annual_production': 8100000
    },
    {
        'brewery_id': 'SAL-JAX',
        'brewery_name': 'SAL Jacksonville Brewery',
        'location': {
            'city': 'Jacksonville',
            'state': 'Florida',
            'coordinates': {'latitude': 30.3322, 'longitude': -81.6557},
            'region': 'Southeast'
        },
        'annual_capacity_barrels': 5500000,
        'type': 'regional',
        'established': 1969,
        'products': ['SAL Lager', 'SAL Light', 'Tropical SAL'],
        'annual_production': 4800000
    },
    {
        'brewery_id': 'SAL-CAR',
        'brewery_name': 'SAL Cartersville Brewery',
        'location': {
            'city': 'Cartersville',
            'state': 'Georgia',
            'coordinates': {'latitude': 34.1651, 'longitude': -84.7999},
            'region': 'Southeast'
        },
        'annual_capacity_barrels': 4200000,
        'type': 'regional',
        'established': 1993,
        'products': ['SAL Light', 'Premium SAL', 'Craft SAL Series'],
        'annual_production': 3700000
    },
    {
        'brewery_id': 'SAL-WIL',
        'brewery_name': 'SAL Williamsburg Brewery',
        'location': {
            'city': 'Williamsburg',
            'state': 'Virginia',
            'coordinates': {'latitude': 37.2707, 'longitude': -76.7075},
            'region': 'Southeast'
        },
        'annual_capacity_barrels': 3800000,
        'type': 'specialty',
        'established': 1995,
        'products': ['Craft SAL Series', 'Limited Editions'],
        'annual_production': 3100000
    },
    {
        'brewery_id': 'SAL-COL',
        'brewery_name': 'SAL Columbus Brewery',
        'location': {
            'city': 'Columbus',
            'state': 'Ohio',
            'coordinates': {'latitude': 39.9612, 'longitude': -82.9988},
            'region': 'Midwest'
        },
        'annual_capacity_barrels': 6800000,
        'type': 'major',
        'established': 1968,
        'products': ['SAL Lager', 'SAL Light', 'Midwest SAL'],
        'annual_production': 5900000
    },
    {
        'brewery_id': 'SAL-NEW',
        'brewery_name': 'SAL Newark Brewery',
        'location': {
            'city': 'Newark',
            'state': 'New Jersey',
            'coordinates': {'latitude': 40.7357, 'longitude': -74.1724},
            'region': 'Northeast'
        },
        'annual_capacity_barrels': 5000000,
        'type': 'regional',
        'established': 1951,
        'products': ['SAL Lager', 'Northeast SAL', 'Urban SAL'],
        'annual_production': 4300000
    }
]

# Total capacity: 68.8 million barrels/year
# Total production: 59.9 million barrels/year
# Utilization rate: ~87%