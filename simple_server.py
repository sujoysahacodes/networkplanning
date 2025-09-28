from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import only the network map router for now
from server.routers import network_map

app = FastAPI(title='SAL Network Dashboard', version='1.0.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Include only the network map router
app.include_router(network_map.router, prefix='/api', tags=['network-map'])

@app.get('/')
def root():
    return {
        'status': 'ok', 
        'service': 'SAL Network Dashboard',
        'dashboard_url': '/api/network-map/interactive-dashboard'
    }