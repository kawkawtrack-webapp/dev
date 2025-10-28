#!/usr/bin/env python3
"""
Script to fix relative imports in router files
"""
import os
import re

def fix_imports_in_file(file_path):
    """Fix relative imports in a single file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix relative imports
    replacements = [
        (r'from \.\.db\.database import', 'from db.database import'),
        (r'from \.\. import models', 'import models'),
        (r'from \.\.models import', 'from models import'),
        (r'from \.\.services import jwt_service', 'from services.core.jwt_service import get_current_user'),
        (r'from \.\.services\.', 'from services.'),
        (r'from \.\.config import', 'from config import'),
        (r'jwt_service\.get_current_user', 'get_current_user'),
    ]
    
    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Fixed imports in {file_path}")

def main():
    """Fix imports in all router files"""
    router_dir = "routers"
    
    if not os.path.exists(router_dir):
        print(f"Router directory {router_dir} not found")
        return
    
    for filename in os.listdir(router_dir):
        if filename.endswith('.py'):
            file_path = os.path.join(router_dir, filename)
            fix_imports_in_file(file_path)
    
    print("All router imports fixed!")

if __name__ == "__main__":
    main()