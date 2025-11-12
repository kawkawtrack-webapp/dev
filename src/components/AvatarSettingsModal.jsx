import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
    FaXmark,
    FaCamera,
    FaUpload,
    FaTrash,
    FaCheck,
    FaArrowRotateLeft,
    FaFloppyDisk,
    FaUser,
    FaPalette,
    FaWandMagicSparkles,
    FaArrowLeft
} from 'react-icons/fa6';
import { useAuth } from '../contexts/AuthContext';

const AvatarSettingsModal = ({ isOpen, onClose, currentAvatar, onSave }) => {
    const { user, token, updateAvatar } = useAuth();
    const [selectedImage, setSelectedImage] = useState(null);
    const [previewUrl, setPreviewUrl] = useState(currentAvatar || null);
    const [isDragging, setIsDragging] = useState(false);
    const [filter, setFilter] = useState('none');
    const fileInputRef = useRef(null);
    const canvasRef = useRef(null);

    // Predefined avatars
    const predefinedAvatars = [
        { id: 1, url: 'https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?q=80&w=1887&auto=format&fit=crop', name: 'Professional' },
        { id: 2, url: 'https://images.unsplash.com/photo-1494790108755-2616b612b786?q=80&w=1887&auto=format&fit=crop', name: 'Smiling' },
        { id: 3, url: 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?q=80&w=1887&auto=format&fit=crop', name: 'Casual' },
        { id: 4, url: 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?q=80&w=1887&auto=format&fit=crop', name: 'Corporate' },
        { id: 5, url: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?q=80&w=1887&auto=format&fit=crop', name: 'Friendly' },
        { id: 6, url: 'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?q=80&w=1887&auto=format&fit=crop', name: 'Modern' }
    ];

    // Avatar backgrounds/colors
    const avatarBackgrounds = [
        { color: 'bg-gradient-to-br from-purple-400 to-pink-400', name: 'Purple Dream' },
        { color: 'bg-gradient-to-br from-blue-400 to-cyan-400', name: 'Ocean Blue' },
        { color: 'bg-gradient-to-br from-green-400 to-emerald-400', name: 'Forest Green' },
        { color: 'bg-gradient-to-br from-orange-400 to-red-400', name: 'Sunset' },
        { color: 'bg-gradient-to-br from-gray-700 to-gray-900', name: 'Dark Mode' },
        { color: 'bg-gradient-to-br from-yellow-400 to-orange-400', name: 'Golden' }
    ];

    const filters = [
        { name: 'none', label: 'Original', style: '' },
        { name: 'grayscale', label: 'B&W', style: 'grayscale(100%)' },
        { name: 'sepia', label: 'Vintage', style: 'sepia(100%)' },
        { name: 'contrast', label: 'High Contrast', style: 'contrast(120%)' },
        { name: 'brightness', label: 'Bright', style: 'brightness(110%)' },
        { name: 'blur', label: 'Soft', style: 'blur(1px)' }
    ];

    useEffect(() => {
        if (selectedImage) {
            const reader = new FileReader();
            reader.onloadend = () => {
                setPreviewUrl(reader.result);
            };
            reader.readAsDataURL(selectedImage);
        }
    }, [selectedImage]);

    const handleFileSelect = (e) => {
        const file = e.target.files[0];
        if (file && file.type.startsWith('image/')) {
            setSelectedImage(file);
        }
    };

    const handleDragOver = (e) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = (e) => {
        e.preventDefault();
        setIsDragging(false);
    };

    const handleDrop = (e) => {
        e.preventDefault();
        setIsDragging(false);
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            setSelectedImage(file);
        }
    };

    const handlePredefinedSelect = (url) => {
        setPreviewUrl(url);
        setSelectedImage(null);
    };

    const handleSave = async () => {
        if (previewUrl && user) {
            // For authenticated users, try to update in backend
            if (token) {
                try {
                    // If it's a file (not a URL), upload it first
                    if (selectedImage && typeof selectedImage !== 'string') {
                        const formData = new FormData();
                        formData.append('avatar', selectedImage);
                        
                        const uploadResponse = await fetch('/api/auth/upload-avatar', {
                            method: 'POST',
                            headers: {
                                'Authorization': `Bearer ${token}`
                            },
                            body: formData
                        });
                        
                        if (uploadResponse.ok) {
                            const uploadResult = await uploadResponse.json();
                            setPreviewUrl(uploadResult.avatar_url);
                        } else {
                            throw new Error('Failed to upload avatar');
                        }
                    }
                    
                    // Update profile with avatar URL
                    const response = await fetch('/api/auth/profile', {
                        method: 'PUT',
                        headers: {
                            'Content-Type': 'application/json',
                            'Authorization': `Bearer ${token}`
                        },
                        body: JSON.stringify({
                            avatar_url: previewUrl
                        })
                    });

                    if (response.ok) {
                        // Update local auth context
                        updateAvatar(previewUrl);
                        
                        // Call original onSave callback if provided
                        if (onSave) {
                            onSave(previewUrl);
                        }
                        
                        onClose();
                    } else {
                        console.error('Failed to update avatar');
                        // Still update locally for now
                        updateAvatar(previewUrl);
                        if (onSave) {
                            onSave(previewUrl);
                        }
                        onClose();
                    }
                } catch (error) {
                    console.error('Error updating avatar:', error);
                    // Fallback to local update
                    updateAvatar(previewUrl);
                    if (onSave) {
                        onSave(previewUrl);
                    }
                    onClose();
                }
            } else {
                // Update avatar locally
                updateAvatar(previewUrl);
                if (onSave) {
                    onSave(previewUrl);
                }
                onClose();
            }
        }
    };

    const handleRemove = () => {
        setPreviewUrl(null);
        setSelectedImage(null);
    };

    const handleReset = () => {
        setPreviewUrl(currentAvatar || null);
        setSelectedImage(null);
        setFilter('none');
    };

    if (!isOpen) return null;

    return (
        <AnimatePresence>
            <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4"
                onClick={onClose}
            >
                <motion.div
                    initial={{ scale: 0.9, opacity: 0 }}
                    animate={{ scale: 1, opacity: 1 }}
                    exit={{ scale: 0.9, opacity: 0 }}
                    className="bg-white rounded-2xl w-full max-w-4xl max-h-[90vh] overflow-hidden"
                    onClick={(e) => e.stopPropagation()}
                >
                    {/* Header */}
                    <div className="bg-gradient-to-r from-green-500 to-blue-500 text-white p-6">
                        <div className="flex justify-between items-center">
                            <button
                                onClick={onClose}
                                className="flex items-center gap-2 text-white/80 hover:text-white transition"
                            >
                                <FaArrowLeft size={18} />
                                <span>Back</span>
                            </button>
                            <h2 className="text-2xl font-bold flex items-center">
                                <FaCamera className="mr-3" />
                                Avatar Settings
                            </h2>
                            <button
                                onClick={onClose}
                                className="text-white/80 hover:text-white transition"
                            >
                                <FaXmark size={24} />
                            </button>
                        </div>
                    </div>

                    <div className="flex flex-col lg:flex-row h-full">
                        {/* Main Content */}
                        <div className="flex-1 p-6 overflow-y-auto">
                            {/* Preview Section */}
                            <div className="mb-8">
                                <h3 className="text-lg font-semibold mb-4">Preview</h3>
                                <div className="flex justify-center">
                                    <div className="relative">
                                        <div className="w-48 h-48 rounded-full overflow-hidden border-4 border-gray-200 shadow-xl">
                                            {previewUrl ? 
                                                <img
                                                    src={previewUrl}
                                                    alt="Avatar preview"
                                                    className="w-full h-full object-cover"
                                                    style={{ filter: filters.find(f => f.name === filter)?.style }}
                                                />
                                             : 
                                                <div className="w-full h-full bg-gray-100 flex items-center justify-center">
                                                    <FaUser className="text-gray-400 text-6xl" />
                                                </div>
                                            }
                                        </div>
                                        <button
                                            onClick={() => fileInputRef.current?.click()}
                                            className="absolute bottom-2 right-2 w-12 h-12 bg-green-500 text-white rounded-full flex items-center justify-center hover:bg-green-600 transition shadow-lg"
                                        >
                                            <FaCamera />
                                        </button>
                                    </div>
                                </div>
                            </div>

                            {/* Upload Section */}
                            <div className="mb-8">
                                <h3 className="text-lg font-semibold mb-4">Upload New Avatar</h3>
                                <div
                                    onDragOver={handleDragOver}
                                    onDragLeave={handleDragLeave}
                                    onDrop={handleDrop}
                                    className={`border-2 border-dashed rounded-xl p-8 text-center transition-colors ${
                                        isDragging
                                            ? 'border-green-500 bg-green-50'
                                            : 'border-gray-300 hover:border-gray-400'
                                    }`}
                                >
                                    <FaUpload className="mx-auto text-4xl text-gray-400 mb-4" />
                                    <p className="text-gray-600 mb-2">Drag and drop your image here, or</p>
                                    <button
                                        onClick={() => fileInputRef.current?.click()}
                                        className="bg-green-500 text-white px-6 py-2 rounded-lg hover:bg-green-600 transition"
                                    >
                                        Browse Files
                                    </button>
                                    <p className="text-sm text-gray-500 mt-2">JPG, PNG, GIF up to 5MB</p>
                                    <input
                                        ref={fileInputRef}
                                        type="file"
                                        accept="image/*"
                                        onChange={handleFileSelect}
                                        className="hidden"
                                    />
                                </div>
                            </div>

                            {/* Filters Section */}
                            {previewUrl && 
                                <div className="mb-8">
                                    <h3 className="text-lg font-semibold mb-4 flex items-center">
                                        <FaWandMagicSparkles className="mr-2" />
                                        Filters
                                    </h3>
                                    <div className="grid grid-cols-3 sm:grid-cols-6 gap-3">
                                        {filters.map((f) => 
                                            <button
                                                key={f.name}
                                                onClick={() => setFilter(f.name)}
                                                className={`p-3 rounded-lg border-2 transition-all ${
                                                    filter === f.name
                                                        ? 'border-green-500 bg-green-50'
                                                        : 'border-gray-200 hover:border-gray-300'
                                                }`}
                                            >
                                                <div
                                                    className="w-12 h-12 mx-auto rounded-full overflow-hidden mb-2"
                                                    style={{ filter: f.style }}
                                                >
                                                    {previewUrl && 
                                                        <img
                                                            src={previewUrl}
                                                            alt={f.label}
                                                            className="w-full h-full object-cover"
                                                        />
                                                    }
                                                </div>
                                                <p className="text-xs">{f.label}</p>
                                            </button>
                                        )}
                                    </div>
                                </div>
                            }
                        </div>

                        {/* Sidebar */}
                        <div className="w-full lg:w-96 bg-gray-50 p-6 border-t lg:border-t-0 lg:border-l border-gray-200">
                            {/* Predefined Avatars */}
                            <div className="mb-8">
                                <h3 className="text-lg font-semibold mb-4">Choose from Library</h3>
                                <div className="grid grid-cols-3 gap-3">
                                    {predefinedAvatars.map((avatar) => 
                                        <button
                                            key={avatar.id}
                                            onClick={() => handlePredefinedSelect(avatar.url)}
                                            className={`relative group overflow-hidden rounded-lg border-2 transition-all ${
                                                previewUrl === avatar.url
                                                    ? 'border-green-500 shadow-lg'
                                                    : 'border-gray-200 hover:border-gray-300'
                                            }`}
                                        >
                                            <img
                                                src={avatar.url}
                                                alt={avatar.name}
                                                className="w-full h-24 object-cover group-hover:scale-110 transition-transform"
                                            />
                                            {previewUrl === avatar.url && 
                                                <div className="absolute top-1 right-1 w-6 h-6 bg-green-500 text-white rounded-full flex items-center justify-center">
                                                    <FaCheck size={12} />
                                                </div>
                                            }
                                        </button>
                                    )}
                                </div>
                            </div>

                            {/* Avatar Backgrounds (for when no image) */}
                            {!previewUrl && 
                                <div className="mb-8">
                                    <h3 className="text-lg font-semibold mb-4 flex items-center">
                                        <FaPalette className="mr-2" />
                                        Avatar Background
                                    </h3>
                                    <div className="grid grid-cols-3 gap-3">
                                        {avatarBackgrounds.map((bg, index) => 
                                            <button
                                                key={index}
                                                className="h-20 rounded-lg overflow-hidden border-2 border-gray-200 hover:border-gray-300 transition"
                                            >
                                                <div className={`w-full h-full ${bg.color}`}></div>
                                            </button>
                                        )}
                                    </div>
                                </div>
                            }

                            {/* Actions */}
                            <div className="space-y-3">
                                <button
                                    onClick={handleSave}
                                    disabled={!previewUrl}
                                    className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white px-6 py-3 rounded-lg font-semibold hover:shadow-lg transition disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
                                >
                                    <FaFloppyDisk className="mr-2" />
                                    Save Changes
                                </button>
                                <button
                                    onClick={handleReset}
                                    className="w-full bg-gray-200 text-gray-700 px-6 py-3 rounded-lg font-semibold hover:bg-gray-300 transition flex items-center justify-center"
                                >
                                    <FaArrowRotateLeft className="mr-2" />
                                    Reset
                                </button>
                                <button
                                    onClick={handleRemove}
                                    className="w-full bg-red-100 text-red-600 px-6 py-3 rounded-lg font-semibold hover:bg-red-200 transition flex items-center justify-center"
                                >
                                    <FaTrash className="mr-2" />
                                    Remove Avatar
                                </button>
                            </div>

                            {/* Tips */}
                            <div className="mt-6 p-4 bg-blue-50 rounded-lg">
                                <p className="text-sm text-blue-800">
                                    <strong>Tip:</strong> Use a high-quality image for best results. Recommended size: 400x400px.
                                </p>
                            </div>
                        </div>
                    </div>
                </motion.div>
            </motion.div>
        </AnimatePresence>
    );
};

export default AvatarSettingsModal;