"""
Swagger UI middleware for serving local assets and handling CSP issues
"""

import os
import gzip
from typing import Callable
from fastapi import Request, Response
from fastapi.responses import HTMLResponse, JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.staticfiles import StaticFiles
import aiofiles
import aiohttp

class SwaggerUIMiddleware(BaseHTTPMiddleware):
    """Middleware to handle Swagger UI assets and provide local fallback"""
    
    def __init__(self, app, local_assets_path: str = None):
        super().__init__(app)
        self.local_assets_path = local_assets_path or os.path.join(os.path.dirname(__file__), '..', 'static', 'swagger-ui')
        self.cdn_base_url = "https://cdn.jsdelivr.net/npm/swagger-ui-dist@"
        
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Check if this is a Swagger UI asset request
        if request.url.path.startswith('/docs') and request.url.path != '/docs':
            return await self._handle_swagger_asset(request)
        
        # For the main docs page, inject custom CSP headers
        if request.url.path == '/docs':
            response = await call_next(request)
            if response.headers.get("content-type", "").startswith("text/html"):
                # Modify the HTML to include local fallback
                response = await self._inject_local_fallback(response)
            return response
        
        return await call_next(request)
    
    async def _handle_swagger_asset(self, request: Request) -> Response:
        """Handle Swagger UI asset requests with local fallback"""
        asset_path = request.url.path.replace('/docs/', '')
        
        # Try to serve from local assets first
        local_file_path = os.path.join(self.local_assets_path, asset_path)
        if os.path.exists(local_file_path):
            return await self._serve_local_file(local_file_path)
        
        # If local file doesn't exist, try to fetch from CDN and cache locally
        try:
            cdn_url = f"{self.cdn_base_url}5.10.5/{asset_path}"
            async with aiohttp.ClientSession() as session:
                async with session.get(cdn_url) as cdn_response:
                    if cdn_response.status == 200:
                        content = await cdn_response.read()
                        # Cache the file locally for future requests
                        await self._cache_asset_locally(asset_path, content)
                        return Response(
                            content=content,
                            headers={
                                "Content-Type": self._get_content_type(asset_path),
                                "Cache-Control": "public, max-age=3600"
                            }
                        )
        except Exception:
            pass
        
        # If all else fails, return 404
        return Response(status_code=404, content="Asset not found")
    
    async def _serve_local_file(self, file_path: str) -> Response:
        """Serve a local file"""
        async with aiofiles.open(file_path, 'rb') as f:
            content = await f.read()
        
        return Response(
            content=content,
            headers={
                "Content-Type": self._get_content_type(file_path),
                "Cache-Control": "public, max-age=3600"
            }
        )
    
    async def _cache_asset_locally(self, asset_path: str, content: bytes):
        """Cache CDN asset locally"""
        try:
            os.makedirs(self.local_assets_path, exist_ok=True)
            local_file_path = os.path.join(self.local_assets_path, asset_path)
            
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(local_file_path), exist_ok=True)
            
            async with aiofiles.open(local_file_path, 'wb') as f:
                await f.write(content)
        except Exception:
            # Ignore caching errors
            pass
    
    async def _inject_local_fallback(self, response: Response) -> Response:
        """Inject local fallback script into Swagger UI HTML"""
        content = b""
        async for chunk in response.body_iterator:
            content += chunk
        
        # Convert to string for modification
        html_content = content.decode('utf-8')
        
        # Inject script to handle CDN failures
        fallback_script = """
        <script>
        // Fallback to local assets if CDN fails
        function loadLocalFallback() {
            const links = document.querySelectorAll('link[href*="cdn.jsdelivr.net"]');
            const scripts = document.querySelectorAll('script[src*="cdn.jsdelivr.net"]');
            
            links.forEach(link => {
                const originalHref = link.href;
                const localPath = originalHref.replace('https://cdn.jsdelivr.net/npm/swagger-ui-dist@5.10.5/', '/docs/');
                link.onerror = function() {
                    link.href = localPath;
                };
            });
            
            scripts.forEach(script => {
                const originalSrc = script.src;
                const localPath = originalSrc.replace('https://cdn.jsdelivr.net/npm/swagger-ui-dist@5.10.5/', '/docs/');
                script.onerror = function() {
                    const newScript = document.createElement('script');
                    newScript.src = localPath;
                    document.head.appendChild(newScript);
                };
            });
        }
        
        // Run fallback after DOM is loaded
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', loadLocalFallback);
        } else {
            loadLocalFallback();
        }
        </script>
        """
        
        # Inject before closing body tag
        html_content = html_content.replace('</body>', fallback_script + '</body>')
        
        return HTMLResponse(
            content=html_content,
            headers=dict(response.headers)
        )
    
    def _get_content_type(self, file_path: str) -> str:
        """Get content type based on file extension"""
        if file_path.endswith('.css'):
            return 'text/css'
        elif file_path.endswith('.js'):
            return 'application/javascript'
        elif file_path.endswith('.png'):
            return 'image/png'
        elif file_path.endswith('.jpg') or file_path.endswith('.jpeg'):
            return 'image/jpeg'
        elif file_path.endswith('.gif'):
            return 'image/gif'
        elif file_path.endswith('.svg'):
            return 'image/svg+xml'
        elif file_path.endswith('.html'):
            return 'text/html'
        else:
            return 'application/octet-stream'


def setup_swagger_ui_local_assets():
    """Create local Swagger UI assets directory structure"""
    assets_path = os.path.join(os.path.dirname(__file__), '..', 'static', 'swagger-ui')
    
    # Create directory structure
    os.makedirs(assets_path, exist_ok=True)
    os.makedirs(os.path.join(assets_path, 'css'), exist_ok=True)
    os.makedirs(os.path.join(assets_path, 'js'), exist_ok=True)
    os.makedirs(os.path.join(assets_path, 'images'), exist_ok=True)
    
    # Create a basic index.html as fallback
    index_html = """<!DOCTYPE html>
<html>
<head>
    <title>Swagger UI</title>
    <link rel="stylesheet" type="text/css" href="/docs/swagger-ui.css">
    <style>
        html { box-sizing: border-box; overflow: -moz-scrollbars-vertical; overflow-y: scroll; }
        *, *:before, *:after { box-sizing: inherit; }
        body { margin:0; background: #fafafa; }
    </style>
</head>
<body>
    <div id="swagger-ui"></div>
    <script src="/docs/swagger-ui-bundle.js"></script>
    <script src="/docs/swagger-ui-standalone-preset.js"></script>
    <script>
        window.onload = function() {
            const ui = SwaggerUIBundle({
                url: '/openapi.json',
                dom_id: '#swagger-ui',
                deepLinking: true,
                presets: [
                    SwaggerUIBundle.presets.apis,
                    SwaggerUIStandalonePreset
                ],
                plugins: [
                    SwaggerUIBundle.plugins.DownloadUrl
                ],
                layout: "StandaloneLayout"
            });
        };
    </script>
</body>
</html>"""
    
    index_path = os.path.join(assets_path, 'index.html')
    if not os.path.exists(index_path):
        with open(index_path, 'w') as f:
            f.write(index_html)
    
    return assets_path