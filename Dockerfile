# Multi-stage Dockerfile for KKT Web Application Backend
# Optimized for Google Cloud Run deployment

# Stage 1: Build stage - Install dependencies
FROM python:3.11-slim as builder

# Set environment variables for build
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies needed for building
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Create and activate virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy and install Python dependencies
COPY backend/requirements.txt /tmp/
RUN pip install --upgrade pip && \
    pip install -r /tmp/requirements.txt

# Stage 2: Runtime stage - Minimal image for production
FROM python:3.11-slim as runtime

# Set environment variables for production
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    DB_TYPE="cloudsql" \
    CLOUD_SQL_CONNECTION_METHOD="cloud_sql_proxy"

# Install runtime dependencies only
RUN apt-get update && apt-get install -y \
    libpq5 \
    curl \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Copy virtual environment from builder stage
COPY --from=builder /opt/venv /opt/venv

# Create non-root user for security
RUN groupadd -r kktuser && useradd -r -g kktuser kktuser

# Set working directory
WORKDIR /app

# Copy application code
COPY backend/ /app/

# Create necessary directories and set permissions
RUN mkdir -p /app/uploads /app/logs /app/static && \
    chown -R kktuser:kktuser /app

# Setup Swagger UI assets
RUN python -c "from scripts.setup_swagger_ui import main; main()" || echo "Swagger UI setup failed, will use CDN fallback"

# Switch to non-root user
USER kktuser

# Health check endpoint
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/ || exit 1

# Expose port 8000 for Cloud Run
EXPOSE 8000

# Run the application with uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]