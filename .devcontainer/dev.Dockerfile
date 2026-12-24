FROM mcr.microsoft.com/devcontainers/python:3

# Chinese font for the share cards of the documentation
RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-noto-cjk \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m pip install --upgrade pip
RUN python3 -m pip install --no-cache-dir uv
