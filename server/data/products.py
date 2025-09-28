# SAL Product Portfolio - Beer products manufactured and distributed

PRODUCTS = [
    # Flagship Products
    {
        'id': 'SAL-LAGER',
        'name': 'SAL Lager',
        'brand_family': 'SAL Classic',
        'type': 'lager',
        'abv': 5.0,
        'packaging': ['12oz bottles', '12oz cans', '16oz cans', '24oz cans', 'draft'],
        'case_configuration': '24 pack',
        'annual_volume_millions': 45.2,
        'market_position': 'flagship',
        'price_tier': 'mainstream',
        'seasonal': False,
        'production_breweries': ['SAL-STL', 'SAL-FTW', 'SAL-BAL', 'SAL-LA', 'SAL-COL', 'SAL-NEW'],
        'launch_year': 1876,
        'target_demographic': 'mass market'
    },
    {
        'id': 'SAL-LIGHT',
        'name': 'SAL Light',
        'brand_family': 'SAL Classic',
        'type': 'light lager',
        'abv': 4.2,
        'packaging': ['12oz bottles', '12oz cans', '16oz cans', 'draft'],
        'case_configuration': '24 pack',
        'annual_volume_millions': 38.7,
        'market_position': 'flagship',
        'price_tier': 'mainstream',
        'seasonal': False,
        'production_breweries': ['SAL-STL', 'SAL-FTW', 'SAL-MER', 'SAL-LA', 'SAL-JAX'],
        'launch_year': 1982,
        'target_demographic': 'health-conscious drinkers'
    },
    
    # Premium Products
    {
        'id': 'SAL-PREMIUM',
        'name': 'Premium SAL',
        'brand_family': 'SAL Premium',
        'type': 'premium lager',
        'abv': 5.5,
        'packaging': ['12oz bottles', '12oz cans', 'draft'],
        'case_configuration': '12 pack',
        'annual_volume_millions': 12.8,
        'market_position': 'premium',
        'price_tier': 'premium',
        'seasonal': False,
        'production_breweries': ['SAL-STL', 'SAL-BAL', 'SAL-CAR'],
        'launch_year': 1896,
        'target_demographic': 'premium seekers'
    },
    {
        'id': 'SAL-MICHELOB',
        'name': 'Michelob SAL',
        'brand_family': 'Michelob SAL',
        'type': 'all-malt lager',
        'abv': 5.0,
        'packaging': ['12oz bottles', 'draft'],
        'case_configuration': '12 pack',
        'annual_volume_millions': 8.3,
        'market_position': 'super premium',
        'price_tier': 'super premium',
        'seasonal': False,
        'production_breweries': ['SAL-STL', 'SAL-FTW'],
        'launch_year': 1896,
        'target_demographic': 'discerning drinkers'
    },
    
    # Regional Specialties
    {
        'id': 'SAL-NATIONAL',
        'name': 'National SAL',
        'brand_family': 'SAL Regional',
        'type': 'lager',
        'abv': 4.6,
        'packaging': ['12oz cans', '16oz cans'],
        'case_configuration': '24 pack',
        'annual_volume_millions': 6.2,
        'market_position': 'regional',
        'price_tier': 'value',
        'seasonal': False,
        'production_breweries': ['SAL-BAL'],
        'launch_year': 1885,
        'target_demographic': 'regional loyalty'
    },
    {
        'id': 'SAL-WEST-COAST',
        'name': 'West Coast SAL',
        'brand_family': 'SAL Regional',
        'type': 'california lager',
        'abv': 4.8,
        'packaging': ['12oz bottles', '12oz cans'],
        'case_configuration': '24 pack',
        'annual_volume_millions': 7.9,
        'market_position': 'regional',
        'price_tier': 'mainstream',
        'seasonal': False,
        'production_breweries': ['SAL-LA'],
        'launch_year': 1954,
        'target_demographic': 'west coast consumers'
    },
    {
        'id': 'SAL-TROPICAL',
        'name': 'Tropical SAL',
        'brand_family': 'SAL Regional',
        'type': 'tropical lager',
        'abv': 4.5,
        'packaging': ['12oz bottles', '12oz cans'],
        'case_configuration': '24 pack',
        'annual_volume_millions': 4.1,
        'market_position': 'regional',
        'price_tier': 'mainstream',
        'seasonal': False,
        'production_breweries': ['SAL-JAX'],
        'launch_year': 1969,
        'target_demographic': 'florida market'
    },
    
    # Craft Series
    {
        'id': 'SAL-CRAFT-IPA',
        'name': 'SAL Craft IPA',
        'brand_family': 'SAL Craft Series',
        'type': 'india pale ale',
        'abv': 6.2,
        'packaging': ['12oz bottles', 'draft'],
        'case_configuration': '6 pack',
        'annual_volume_millions': 2.8,
        'market_position': 'craft',
        'price_tier': 'craft premium',
        'seasonal': False,
        'production_breweries': ['SAL-CAR', 'SAL-WIL'],
        'launch_year': 2010,
        'target_demographic': 'craft beer enthusiasts'
    },
    {
        'id': 'SAL-CRAFT-WHEAT',
        'name': 'SAL Craft Wheat',
        'brand_family': 'SAL Craft Series',
        'type': 'wheat beer',
        'abv': 5.4,
        'packaging': ['12oz bottles', 'draft'],
        'case_configuration': '6 pack',
        'annual_volume_millions': 1.9,
        'market_position': 'craft',
        'price_tier': 'craft premium',
        'seasonal': False,
        'production_breweries': ['SAL-CAR', 'SAL-WIL'],
        'launch_year': 2012,
        'target_demographic': 'craft beer enthusiasts'
    },
    
    # Seasonal Products
    {
        'id': 'SAL-SUMMER',
        'name': 'SAL Summer Ale',
        'brand_family': 'SAL Seasonal',
        'type': 'summer ale',
        'abv': 4.9,
        'packaging': ['12oz bottles', '12oz cans'],
        'case_configuration': '12 pack',
        'annual_volume_millions': 3.4,
        'market_position': 'seasonal',
        'price_tier': 'premium',
        'seasonal': True,
        'season': 'summer',
        'production_breweries': ['SAL-MER', 'SAL-CAR'],
        'launch_year': 2005,
        'target_demographic': 'seasonal drinkers'
    },
    {
        'id': 'SAL-WINTER',
        'name': 'SAL Winter Lager',
        'brand_family': 'SAL Seasonal',
        'type': 'winter lager',
        'abv': 5.8,
        'packaging': ['12oz bottles'],
        'case_configuration': '12 pack',
        'annual_volume_millions': 2.1,
        'market_position': 'seasonal',
        'price_tier': 'premium',
        'seasonal': True,
        'season': 'winter',
        'production_breweries': ['SAL-STL', 'SAL-MER'],
        'launch_year': 2008,
        'target_demographic': 'seasonal drinkers'
    }
]

# Total product volume: 133.4 million cases/year
# Product categories: Flagship (62%), Premium (16%), Regional (14%), Craft (4%), Seasonal (4%)