// Cache-busting script for development
// Run this in browser console to force refresh modules

console.log('🔄 Forcing module refresh...');

// Clear any cached modules
if (typeof window !== 'undefined') {
  // Force reload of React components
  delete window.__reactRefreshInjected;
  
  // Clear any module cache if exists
  if (window.__vite_plugin_react_preamble_installed__) {
    delete window.__vite_plugin_react_preamble_installed__;
  }
  
  console.log('✅ Cache cleared, refreshing page...');
  
  // Force hard refresh
  setTimeout(() => {
    window.location.reload(true);
  }, 100);
}

// Export for manual use
window.forceRefresh = function() {
  console.log('🔄 Manual force refresh triggered...');
  window.location.reload(true);
};