# Keep the same upstream Classic template, icons and rendering engine.
FROM ghcr.io/lowlighter/metrics@sha256:b8013996b12be3ea049fad2e18db6b31083575a197e43ed63a690a094b9164fb
WORKDIR /metrics/source/plugins/core
RUN mv index.mjs upstream.mjs
COPY core.mjs index.mjs
COPY public-repositories.json .
WORKDIR /metrics
