FROM python:3.12-slim-bookworm@sha256:392307d22300de8b5986851a12d9176dfc0fc073e65bf6523ebd7dcbeb23564e
ENV PYTHONDONTWRITEBYTECODE=1 PIP_DISABLE_PIP_VERSION_CHECK=1
RUN apt-get update && apt-get install -y --no-install-recommends util-linux procps && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5
RUN mkdir -p /app/dispatch /logs/verifier
COPY . /tests
RUN chmod 0700 /tests && chmod -R u+rwX,go-rwx /tests && chmod 0755 /app /app/dispatch && chmod 0700 /logs/verifier
WORKDIR /tests
