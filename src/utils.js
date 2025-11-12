export const formatDate = (date) => {
  return new Date(date).toISOString().split('T')[0];
};

export const formatTime = (date) => {
  return new Date(date).toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit' });
};
