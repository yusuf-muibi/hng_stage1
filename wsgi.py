import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/string-analyzer-service'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Import the FastAPI app
from app import app as application

# FastAPI uses ASGI, but PythonAnywhere requires WSGI
# We'll use uvicorn's ASGI to WSGI adapter
from uvicorn.middleware.wsgi import WSGIMiddleware

# Note: For better performance on PythonAnywhere, we keep the ASGI app
# PythonAnywhere will handle it correctly