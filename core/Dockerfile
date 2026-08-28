FROM ghcr.io/alpkeskin/rota:2.2.2@sha256:5badc1afb49867b59dd3502c71db09b5c9fdc29a0beae43fafd390000f2afa44

USER root
RUN apk add --no-cache postgresql-client
COPY railway-entrypoint.sh /usr/local/bin/railway-entrypoint
RUN chmod 0755 /usr/local/bin/railway-entrypoint
USER appuser

ENTRYPOINT ["/usr/local/bin/railway-entrypoint"]
