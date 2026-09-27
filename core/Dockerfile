FROM ghcr.io/alpkeskin/rota:2.3.0@sha256:1903568166caed3e76a9edf1304b11729396b95c1644d56c7380c3159d9f7c82

USER root
RUN apk add --no-cache postgresql-client
COPY railway-entrypoint.sh /usr/local/bin/railway-entrypoint
RUN chmod 0755 /usr/local/bin/railway-entrypoint
USER appuser

ENTRYPOINT ["/usr/local/bin/railway-entrypoint"]
