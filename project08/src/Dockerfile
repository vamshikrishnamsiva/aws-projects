# Stage 1: Build stage
FROM python:3.11-slim-bookworm AS builder

WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies into a separate directory
RUN pip install --no-cache-dir --target=/app/dependencies -r requirements.txt

# Stage 2: Runtime stage
FROM gcr.io/distroless/python3-debian12:nonroot

WORKDIR /app

# Copy installed dependencies from builder
COPY --from=builder /app/dependencies /app/dependencies

# Copy application code
COPY app.py .

# Set Python dependency path
ENV PYTHONPATH=/app/dependencies

# Expose application port
EXPOSE 3000

# Run application
CMD ["app.py"]