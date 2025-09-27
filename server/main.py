from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import wholesalers, warehouses, production

app = FastAPI(title='Network Planning API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(wholesalers.router, prefix='/api/wholesalers', tags=['wholesalers'])
app.include_router(warehouses.router, prefix='/api/warehouses', tags=['warehouses'])
app.include_router(production.router, prefix='/api/production', tags=['production'])

@app.get('/')
def root():
    return {'status': 'ok', 'service': 'Network Planning'}
