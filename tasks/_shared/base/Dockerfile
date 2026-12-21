FROM node:24-bookworm-slim
RUN apt-get update -qq && apt-get install -y -qq git ca-certificates procps python3 >/dev/null && rm -rf /var/lib/apt/lists/* && mkdir -p /var/log/bench
WORKDIR /app
