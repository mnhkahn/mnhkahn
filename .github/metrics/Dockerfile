# The official Classic renderer, with its public-repository query paged in small batches.
FROM ghcr.io/lowlighter/metrics@sha256:b8013996b12be3ea049fad2e18db6b31083575a197e43ed63a690a094b9164fb
WORKDIR /metrics
COPY repositories.graphql source/plugins/base/queries/repositories.graphql
# Compare the response to the requested page size, not the overall 1,000-repository cap.
RUN grep -q 'if (pushed < repositories)' source/plugins/base/index.mjs && \
    sed -i 's/if (pushed < repositories)/if (pushed < Math.min(repositories, _batch))/' source/plugins/base/index.mjs
