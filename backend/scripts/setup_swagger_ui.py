"""
Script to download and setup local Swagger UI assets
"""

import os
import sys
import requests
import zipfile
import io
from pathlib import Path

def download_swagger_ui():
    """Download Swagger UI assets from GitHub releases"""
    print("Setting up local Swagger UI assets...")
    
    # Create static directory structure
    static_dir = Path(__file__).parent.parent / "static" / "swagger-ui"
    static_dir.mkdir(parents=True, exist_ok=True)
    
    # Download Swagger UI from GitHub releases
    swagger_ui_version = "5.10.5"
    download_url = f"https://github.com/swagger-api/swagger-ui/archive/refs/tags/v{swagger_ui_version}.zip"
    
    try:
        print(f"Downloading Swagger UI v{swagger_ui_version}...")
        response = requests.get(download_url, timeout=30)
        response.raise_for_status()
        
        # Extract the zip file
        print("Extracting Swagger UI assets...")
        with zipfile.ZipFile(io.BytesIO(response.content)) as zip_ref:
            # Extract only the dist folder contents
            for file_info in zip_ref.filelist:
                if file_info.filename.startswith(f"swagger-ui-{swagger_ui_version}/dist/"):
                    # Remove the prefix and extract to our static directory
                    relative_path = file_info.filename[len(f"swagger-ui-{swagger_ui_version}/dist/"):]
                    if relative_path:  # Skip the root dist folder
                        target_path = static_dir / relative_path
                        target_path.parent.mkdir(parents=True, exist_ok=True)
                        
                        with open(target_path, 'wb') as f:
                            f.write(zip_ref.read(file_info.filename))
        
        print(f"Swagger UI assets successfully installed to: {static_dir}")
        return True
        
    except Exception as e:
        print(f"Error downloading Swagger UI: {e}")
        return False

def create_custom_swagger_html():
    """Create a custom Swagger UI HTML file with local assets"""
    static_dir = Path(__file__).parent.parent / "static" / "swagger-ui"
    
    custom_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KawKawTrack API - Swagger UI</title>
    <link rel="stylesheet" type="text/css" href="/static/swagger-ui/swagger-ui.css">
    <style>
        html {
            box-sizing: border-box;
            overflow: -moz-scrollbars-vertical;
            overflow-y: scroll;
        }
        *, *:before, *:after {
            box-sizing: inherit;
        }
        body {
            margin: 0;
            background: #fafafa;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        }
        .swagger-ui .topbar {
            background-color: #1f2937;
            border-bottom: 1px solid #374151;
        }
        .swagger-ui .topbar .download-url-wrapper {
            display: none;
        }
    </style>
    <link rel="icon" type="image/png" href="/static/swagger-ui/favicon-32x32.png" sizes="32x32" />
    <link rel="icon" type="image/png" href="/static/swagger-ui/favicon-16x16.png" sizes="16x16" />
</head>
<body>
    <div id="swagger-ui"></div>
    <script src="/static/swagger-ui/swagger-ui-bundle.js"></script>
    <script src="/static/swagger-ui/swagger-ui-standalone-preset.js"></script>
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
                layout: "StandaloneLayout",
                defaultModelsExpandDepth: 2,
                defaultModelExpandDepth: 2,
                docExpansion: "list",
                tryItOutEnabled: true,
                displayRequestDuration: true,
                filter: true,
                supportedSubmitMethods: ['get', 'post', 'put', 'delete', 'patch']
            });
        };
    </script>
</body>
</html>"""
    
    html_path = static_dir / "index.html"
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(custom_html)
    
    print(f"Custom Swagger UI HTML created at: {html_path}")

def main():
    """Main setup function"""
    print("Setting up local Swagger UI for KawKawTrack API...")
    
    # Download Swagger UI assets
    if download_swagger_ui():
        # Create custom HTML
        create_custom_swagger_html()
        print("\n✅ Swagger UI setup completed successfully!")
        print("You can now access Swagger UI at: http://localhost:8000/docs")
        print("Local assets are served from: /static/swagger-ui/")
    else:
        print("\n❌ Failed to setup Swagger UI assets")
        sys.exit(1)

if __name__ == "__main__":
    main()