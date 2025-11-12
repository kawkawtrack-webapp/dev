"""
Swagger UI Configuration for KawKawTrack Application

This module provides configuration for Swagger UI with proper CSP headers
and local asset fallback support.
"""

import os
from typing import Dict, List

class SwaggerConfig:
    """Configuration class for Swagger UI setup"""
    
    # CDN URLs for Swagger UI assets
    CDN_BASE_URL = "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5.10.5"
    
    # Local asset paths
    LOCAL_ASSETS_PATH = os.path.join(os.path.dirname(__file__), "static", "swagger-ui")
    
    # CSP configuration for Swagger UI
    SWAGGER_CSP_DIRECTIVES = {
        "default-src": ["'self'"],
        "script-src": ["'self'", "'unsafe-inline'", "'unsafe-eval'", "https://cdn.jsdelivr.net"],
        "style-src": ["'self'", "'unsafe-inline'", "https://cdn.jsdelivr.net"],
        "img-src": ["'self'", "data:", "https:"],
        "font-src": ["'self'", "https://cdn.jsdelivr.net"],
        "connect-src": [
            "'self'", 
            "https://api.google.com", 
            "https://generativelanguage.googleapis.com",
            "https://cdn.jsdelivr.net"
        ]
    }
    
    # Standard CSP for other routes
    STANDARD_CSP_DIRECTIVES = {
        "default-src": ["'self'"],
        "script-src": ["'self'", "'unsafe-inline'", "'unsafe-eval'"],
        "style-src": ["'self'", "'unsafe-inline'"],
        "img-src": ["'self'", "data:", "https:"],
        "font-src": ["'self'"],
        "connect-src": [
            "'self'", 
            "https://api.google.com", 
            "https://generativelanguage.googleapis.com"
        ]
    }
    
    @classmethod
    def get_csp_header(cls, is_swagger_route: bool = False) -> str:
        """
        Generate CSP header based on route type
        
        Args:
            is_swagger_route: Whether this is a Swagger UI route
            
        Returns:
            CSP header string
        """
        directives = cls.SWAGGER_CSP_DIRECTIVES if is_swagger_route else cls.STANDARD_CSP_DIRECTIVES
        
        csp_parts = []
        for directive, sources in directives.items():
            csp_parts.append(f"{directive} {' '.join(sources)}")
        
        return "; ".join(csp_parts)
    
    @classmethod
    def get_swagger_html(cls) -> str:
        """
        Generate custom Swagger UI HTML with error handling
        
        Returns:
            HTML content for Swagger UI
        """
        return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="Content-Security-Policy" content="{cls.get_csp_header(is_swagger_route=True)}">
    <title>KawKawTrack API - Swagger UI</title>
    <link rel="stylesheet" type="text/css" href="{cls.CDN_BASE_URL}/swagger-ui.css">
    <style>
        html {{
            box-sizing: border-box;
            overflow: -moz-scrollbars-vertical;
            overflow-y: scroll;
        }}
        *, *:before, *:after {{
            box-sizing: inherit;
        }}
        body {{
            margin: 0;
            background: #fafafa;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        }}
        .swagger-ui .topbar {{
            background-color: #1f2937;
            border-bottom: 1px solid #374151;
        }}
        .swagger-ui .topbar .download-url-wrapper {{
            display: none;
        }}
        .error-container {{
            display: none;
            padding: 20px;
            background-color: #fee;
            border: 1px solid #fcc;
            border-radius: 4px;
            margin: 20px;
        }}
        .loading-container {{
            display: flex;
            justify-content: center;
            align-items: center;
            height: 200px;
            font-size: 18px;
            color: #666;
        }}
    </style>
</head>
<body>
    <div id="loading-container" class="loading-container">
        Loading Swagger UI...
    </div>
    <div id="error-container" class="error-container">
        <h3>🚨 Swagger UI Loading Issues Detected</h3>
        <p><strong>Problem:</strong> External CDN resources are being blocked by Content Security Policy (CSP).</p>
        <p><strong>Solution:</strong> The server needs to be configured to allow CDN resources for Swagger UI.</p>
        <p><strong>Next Steps:</strong></p>
        <ul>
            <li>Check browser console for specific CSP errors</li>
            <li>Ensure server CSP headers include <code>https://cdn.jsdelivr.net</code></li>
            <li>Contact your administrator to update security configuration</li>
        </ul>
        <button onclick="retryLoading()" style="padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer;">Retry Loading</button>
        <button onclick="showDiagnosticInfo()" style="padding: 10px 20px; background: #6c757d; color: white; border: none; border-radius: 4px; cursor: pointer; margin-left: 10px;">Show Diagnostic Info</button>
    </div>
    <div id="swagger-ui" style="display: none;"></div>
    
    <script src="{cls.CDN_BASE_URL}/swagger-ui-bundle.js"></script>
    <script src="{cls.CDN_BASE_URL}/swagger-ui-standalone-preset.js"></script>
    
    <script>
        let retryCount = 0;
        const maxRetries = 3;
        
        function showError() {{
            document.getElementById('loading-container').style.display = 'none';
            document.getElementById('error-container').style.display = 'block';
            document.getElementById('swagger-ui').style.display = 'none';
        }}
        
        function hideError() {{
            document.getElementById('loading-container').style.display = 'none';
            document.getElementById('error-container').style.display = 'none';
            document.getElementById('swagger-ui').style.display = 'block';
        }}
        
        function showLoading() {{
            document.getElementById('loading-container').style.display = 'flex';
            document.getElementById('error-container').style.display = 'none';
            document.getElementById('swagger-ui').style.display = 'none';
        }}
        
        function retryLoading() {{
            retryCount++;
            if (retryCount <= maxRetries) {{
                showLoading();
                setTimeout(initializeSwaggerUI, 1000);
            }} else {{
                showError();
                alert('Maximum retry attempts reached. Please check your CSP configuration.');
            }}
        }}
        
        function showDiagnosticInfo() {{
            const info = {{
                userAgent: navigator.userAgent,
                cspMeta: document.querySelector('meta[http-equiv="Content-Security-Policy"]')?.getAttribute('content'),
                swaggerUIBundleDefined: typeof SwaggerUIBundle !== 'undefined',
                timestamp: new Date().toISOString()
            }};
            
            alert('Diagnostic Information:\\n\\n' + JSON.stringify(info, null, 2));
            console.log('Swagger UI Diagnostic Info:', info);
        }}
        
        function initializeSwaggerUI() {{
            try {{
                if (typeof SwaggerUIBundle === 'undefined') {{
                    throw new Error('SwaggerUIBundle is not defined - CDN may be blocked');
                }}
                
                const ui = SwaggerUIBundle({{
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
                    layout: "StandaloneLayout",
                    defaultModelsExpandDepth: 2,
                    defaultModelExpandDepth: 2,
                    docExpansion: "list",
                    tryItOutEnabled: true,
                    displayRequestDuration: true,
                    filter: true,
                    supportedSubmitMethods: ['get', 'post', 'put', 'delete', 'patch'],
                    onComplete: function() {{
                        console.log('✅ Swagger UI loaded successfully');
                        hideError();
                    }},
                    onFailure: function(error) {{
                        console.error('❌ Swagger UI failed to load:', error);
                        if (retryCount >= maxRetries) {{
                            showError();
                        }}
                    }}
                }});
                
            }} catch (error) {{
                console.error('❌ Error initializing Swagger UI:', error);
                showError();
            }}
        }}
        
        // Handle script loading errors
        window.addEventListener('error', function(e) {{
            if (e.filename && e.filename.includes('swagger-ui')) {{
                console.error('❌ Swagger UI script failed to load:', e.message);
                if (retryCount >= maxRetries) {{
                    showError();
                }}
            }}
        }}, true);
        
        // Initialize when page loads
        window.onload = function() {{
            console.log('🚀 Initializing Swagger UI...');
            setTimeout(function() {{
                initializeSwaggerUI();
            }}, 1000); // Give time for CDN to load
        }};
    </script>
</body>
</html>
        """
    
    @classmethod
    def is_swagger_route(cls, path: str) -> bool:
        """
        Check if a path is a Swagger UI route
        
        Args:
            path: Request path
            
        Returns:
            True if this is a Swagger UI route
        """
        return (
            path.startswith('/docs') or 
            path.startswith('/redoc') or
            path.startswith('/openapi.json')
        )