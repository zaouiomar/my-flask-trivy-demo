FROM python:3.8-slim

WORKDIR /app

# VULNERABILITY 5: Running as root (Trivy flags this)
USER root

# VULNERABILITY 6: Exposing SSH port (Trivy flags this)
EXPOSE 22

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app.py .

CMD ["python", "app.py"]





# FROM python:3.12-slim

# WORKDIR /app

# # Create a non-root user
# RUN useradd -m appuser
# USER appuser

# COPY requirements.txt .
# RUN pip install -r requirements.txt

# COPY app.py .

# # THIS IS THE FIX: Tell Docker how to check if the app is alive using Python
# HEALTHCHECK --interval=30s --timeout=5s \
#  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/')" || exit 1

# CMD ["python", "app.py"]
