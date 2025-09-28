from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["Web Pages"])

@router.get("/", response_class=HTMLResponse)
async def home():
    """Simple test home page"""
    return HTMLResponse(content="""
    <!DOCTYPE html>
    <html>
    <head>
        <title>SAL Brewing Company - Test</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <div class="container mt-5">
            <h1>SAL Brewing Company</h1>
            <p>Network Operations Dashboard</p>
            <div class="row">
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-body">
                            <h5>Breweries</h5>
                            <h2>10</h2>
                        </div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-body">
                            <h5>Distribution Centers</h5>
                            <h2>42</h2>
                        </div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-body">
                            <h5>Wholesalers</h5>
                            <h2>390+</h2>
                        </div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-body">
                            <h5>Routes</h5>
                            <h2>2,847</h2>
                        </div>
                    </div>
                </div>
            </div>
            <div class="mt-4">
                <a href="/api/network-map/interactive-dashboard" class="btn btn-primary">Network Map</a>
                <a href="/api/production" class="btn btn-success">Production</a>
                <a href="/api/warehouses" class="btn btn-info">Warehouses</a>
                <a href="/api/wholesalers" class="btn btn-warning">Wholesalers</a>
            </div>
        </div>
    </body>
    </html>
    """)

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    """Redirect to home"""
    return await home()

@router.get("/test", response_class=HTMLResponse)
async def test():
    """Simple test endpoint"""
    return HTMLResponse(content="<h1>Test page works!</h1>")