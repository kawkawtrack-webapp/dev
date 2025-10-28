import os
import uuid
import aiofiles
from PIL import Image
import io
from typing import Tuple, Optional
from fastapi import UploadFile, HTTPException

class ImageService:
    """Service for handling image uploads and processing"""
    
    def __init__(self, upload_dir: str = "uploads/meal_images"):
        self.upload_dir = upload_dir
        self.max_file_size = 10 * 1024 * 1024  # 10MB
        self.allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}
        self.max_dimensions = (2048, 2048)
        
        # Create upload directory if it doesn't exist
        os.makedirs(upload_dir, exist_ok=True)
    
    def _validate_image(self, file: UploadFile) -> None:
        """Validate uploaded image file"""
        # Check file size
        if hasattr(file, 'size') and file.size > self.max_file_size:
            raise HTTPException(
                status_code=413,
                detail=f"File too large. Maximum size is {self.max_file_size // (1024*1024)}MB"
            )
        
        # Check file extension
        if file.filename:
            ext = os.path.splitext(file.filename)[1].lower()
            if ext not in self.allowed_extensions:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid file type. Allowed types: {', '.join(self.allowed_extensions)}"
                )
        
        # Check content type
        if file.content_type and not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="File must be an image"
            )
    
    def _process_image(self, image_data: bytes) -> Tuple[bytes, Tuple[int, int]]:
        """Process and optimize image"""
        try:
            # Open image
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode in ('RGBA', 'P'):
                image = image.convert('RGB')
            
            # Resize if too large
            if image.size[0] > self.max_dimensions[0] or image.size[1] > self.max_dimensions[1]:
                image.thumbnail(self.max_dimensions, Image.Resampling.LANCZOS)
            
            # Save optimized image
            output = io.BytesIO()
            image.save(output, format='JPEG', quality=85, optimize=True)
            processed_data = output.getvalue()
            
            return processed_data, image.size
            
        except Exception as e:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid image file: {str(e)}"
            )
    
    async def save_image(self, file: UploadFile) -> Tuple[str, str, int, Tuple[int, int]]:
        """
        Save uploaded image file
        
        Returns:
            Tuple of (filename, file_path, file_size, dimensions)
        """
        # Validate file
        self._validate_image(file)
        
        # Read file content
        content = await file.read()
        
        # Process image
        processed_content, dimensions = self._process_image(content)
        
        # Generate unique filename
        file_ext = os.path.splitext(file.filename or "image.jpg")[1].lower()
        if file_ext not in self.allowed_extensions:
            file_ext = ".jpg"
        
        unique_filename = f"{uuid.uuid4()}{file_ext}"
        file_path = os.path.join(self.upload_dir, unique_filename)
        
        # Save file
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(processed_content)
        
        return unique_filename, file_path, len(processed_content), dimensions
    
    async def get_image_data(self, file_path: str) -> Optional[bytes]:
        """Read image data from file"""
        try:
            if not os.path.exists(file_path):
                return None
                
            async with aiofiles.open(file_path, 'rb') as f:
                return await f.read()
        except Exception:
            return None
    
    def delete_image(self, file_path: str) -> bool:
        """Delete image file"""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception:
            return False
    
    def get_image_url(self, filename: str) -> str:
        """Get URL for accessing image"""
        return f"/api/images/{filename}"