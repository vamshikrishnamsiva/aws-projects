From python:3.13-slim-trixie AS builder

WORKDIR /app

COPY requirements.txt .

# --no-cache-dir: prevents pip from keeping its download cache, reducing unnecessary files.
# ----prefix=/install: Tells pip to install packages under /install instead of its usual system location.
RUN python -m pip install --no-cache-dir --prefix=/install -r requirements.txt 

FROM gcr.io/distroless/python3-debian13:nonroot

WORKDIR /app

# Copy dependencies from the builder stage
COPY --from=builder /install /usr/local

# Copy application code
COPY src/ .

EXPOSE 5000


# CMD [ "python", "app.py" ]
CMD [ "app.py" ]