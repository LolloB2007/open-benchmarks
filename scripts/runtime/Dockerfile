FROM node:24-bookworm-slim
ARG TASK_RUNTIME
RUN case "$TASK_RUNTIME" in \
      r) packages='r-base-core' ;; \
      tex) packages='texlive-latex-base texlive-latex-recommended texlive-fonts-recommended cm-super-minimal poppler-utils' ;; \
      *) exit 2 ;; \
    esac \
    && apt-get update -qq \
    && apt-get install -y --no-install-recommends git ca-certificates procps python3 $packages \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /var/log/bench
WORKDIR /app
