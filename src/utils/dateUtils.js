export const formatTimestamp = (date) => {
  if (!date) return '';
  const dateObject = new Date(date);
  if (isNaN(dateObject.getTime())) {
    return '';
  }
  return dateObject.toLocaleString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: 'numeric',
    minute: 'numeric',
    second: 'numeric',
  });
};

export const formatDate = (date) => {
    if (!date) return '';
    const dateObject = new Date(date);
    if (isNaN(dateObject.getTime())) {
        return '';
    }
    return dateObject.toISOString().split('T')[0];
}

export const formatTime = (date) => {
    if (!date) return '';
    const dateObject = new Date(date);
    if (isNaN(dateObject.getTime())) {
        return '';
    }
    return dateObject.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit',
        hour12: false
    });
}