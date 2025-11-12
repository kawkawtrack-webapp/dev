/**
 * Image Compression Utility
 * Provides functions to compress images before upload to improve performance
 */

/**
 * Compress an image file with configurable quality and dimensions
 * @param {File} file - The image file to compress
 * @param {Object} options - Compression options
 * @param {number} options.maxWidth - Maximum width of the compressed image (default: 1200)
 * @param {number} options.maxHeight - Maximum height of the compressed image (default: 1200)
 * @param {number} options.quality - JPEG quality (0.1 to 1.0, default: 0.8)
 * @param {string} options.outputFormat - Output format ('jpeg', 'png', 'webp', default: 'jpeg')
 * @returns {Promise<File>} - Compressed image file
 */
export const compressImage = async (file, options = {}) => {
  const {
    maxWidth = 1200,
    maxHeight = 1200,
    quality = 0.8,
    outputFormat = 'jpeg'
  } = options;

  return new Promise((resolve, reject) => {
    // Validate input
    if (!file || !file.type.startsWith('image/')) {
      reject(new Error('Invalid file type. Please provide an image file.'));
      return;
    }

    // Create canvas and context
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const img = new window.Image();

    img.onload = () => {
      try {
        // Calculate new dimensions maintaining aspect ratio
        const { width, height } = calculateDimensions(
          img.width, 
          img.height, 
          maxWidth, 
          maxHeight
        );

        // Set canvas dimensions
        canvas.width = width;
        canvas.height = height;

        // Draw and compress image
        ctx.drawImage(img, 0, 0, width, height);

        // Convert to blob with specified format and quality
        canvas.toBlob(
          (blob) => {
            if (!blob) {
              reject(new Error('Failed to compress image'));
              return;
            }

            // Create new File object with compressed blob
            const compressedFile = new File(
              [blob], 
              `compressed_${file.name.replace(/\.[^/.]+$/, '')}.${outputFormat}`,
              { 
                type: `image/${outputFormat}`,
                lastModified: Date.now()
              }
            );

            resolve(compressedFile);
          },
          `image/${outputFormat}`,
          quality
        );
      } catch (error) {
        reject(new Error(`Image compression failed: ${error.message}`));
      }
    };

    img.onerror = () => {
      reject(new Error('Failed to load image for compression'));
    };

    // Load the image
    img.src = URL.createObjectURL(file);
  });
};

/**
 * Calculate new dimensions maintaining aspect ratio
 * @param {number} originalWidth - Original image width
 * @param {number} originalHeight - Original image height
 * @param {number} maxWidth - Maximum allowed width
 * @param {number} maxHeight - Maximum allowed height
 * @returns {Object} - Object with width and height
 */
const calculateDimensions = (originalWidth, originalHeight, maxWidth, maxHeight) => {
  let { width, height } = { width: originalWidth, height: originalHeight };

  // If image is already within limits, return original dimensions
  if (width <= maxWidth && height <= maxHeight) {
    return { width, height };
  }

  // Calculate aspect ratio
  const aspectRatio = width / height;

  // Resize based on the limiting dimension
  if (width > maxWidth) {
    width = maxWidth;
    height = width / aspectRatio;
  }

  if (height > maxHeight) {
    height = maxHeight;
    width = height * aspectRatio;
  }

  return { 
    width: Math.round(width), 
    height: Math.round(height) 
  };
};

/**
 * Get image file size in human-readable format
 * @param {File} file - Image file
 * @returns {string} - Formatted file size string
 */
export const getImageSize = (file) => {
  const bytes = file.size;
  if (bytes === 0) return '0 Bytes';

  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));

  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

/**
 * Validate image file
 * @param {File} file - File to validate
 * @param {Object} constraints - Validation constraints
 * @param {number} constraints.maxSize - Maximum file size in bytes (default: 10MB)
 * @param {Array} constraints.allowedTypes - Allowed MIME types (default: common image types)
 * @returns {Object} - Validation result with isValid and message
 */
export const validateImage = (file, constraints = {}) => {
  const {
    maxSize = 10 * 1024 * 1024, // 10MB default
    allowedTypes = [
      'image/jpeg',
      'image/jpg', 
      'image/png',
      'image/webp',
      'image/gif'
    ]
  } = constraints;

  // Check file type
  if (!allowedTypes.includes(file.type)) {
    return {
      isValid: false,
      message: `Invalid file type. Allowed types: ${allowedTypes.map(type => type.split('/')[1]).join(', ')}`
    };
  }

  // Check file size
  if (file.size > maxSize) {
    return {
      isValid: false,
      message: `File too large. Maximum size: ${getImageSize(new File([], '', { size: maxSize }))}`
    };
  }

  return {
    isValid: true,
    message: 'Image is valid'
  };
};

/**
 * Create a preview URL for an image file
 * @param {File} file - Image file
 * @returns {string} - Preview URL
 */
export const createPreviewUrl = (file) => {
  return URL.createObjectURL(file);
};

/**
 * Clean up preview URLs to prevent memory leaks
 * @param {string} url - Preview URL to revoke
 */
export const revokePreviewUrl = (url) => {
  if (url && url.startsWith('blob:')) {
    URL.revokeObjectURL(url);
  }
};

/**
 * Batch compress multiple images
 * @param {File[]} files - Array of image files
 * @param {Object} options - Compression options
 * @param {Function} onProgress - Progress callback (optional)
 * @returns {Promise<File[]>} - Array of compressed files
 */
export const compressImages = async (files, options = {}, onProgress) => {
  const compressedFiles = [];
  const total = files.length;

  for (let i = 0; i < total; i++) {
    try {
      const compressed = await compressImage(files[i], options);
      compressedFiles.push(compressed);
      
      if (onProgress) {
        onProgress({
          completed: i + 1,
          total,
          percentage: Math.round(((i + 1) / total) * 100),
          currentFile: files[i].name
        });
      }
    } catch (error) {
      console.error(`Failed to compress ${files[i].name}:`, error);
      // Add original file if compression fails
      compressedFiles.push(files[i]);
    }
  }

  return compressedFiles;
};

export default {
  compressImage,
  getImageSize,
  validateImage,
  createPreviewUrl,
  revokePreviewUrl,
  compressImages
};