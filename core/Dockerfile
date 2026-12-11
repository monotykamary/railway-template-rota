FROM ghcr.io/alpkeskin/rota:2.4.0@sha256:824157ed05411ea76e1f3d548cb6a71275843d2ba4542647ea96b9e0d5ca0afd

USER root
RUN apk add --no-cache postgresql-client
COPY railway-entrypoint.sh /usr/local/bin/railway-entrypoint
RUN chmod 0755 /usr/local/bin/railway-entrypoint
USER appuser

ENTRYPOINT ["/usr/local/bin/railway-entrypoint"]
