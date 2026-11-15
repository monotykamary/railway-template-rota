# Dependency candidate — 2026-11-15

Advance only the same-origin Gateway Caddy image from 2.11.7 to stable 2.11.9 by exact digest. Keep Rota core/dashboard and TimescaleDB 2.30.2-pg17 unchanged; no PostgreSQL-major or Timescale extension migration is attempted. All production FROM references remain pinned.

The boat test adds one explicitly validation-only, digest-pinned Caddy HTTP responder named `fixture`; it is never part of the production candidate JSON. It is an owned mock upstream, not a public proxy target. Tests cover Gateway UI/API, wrong administrator login, unauthenticated management rejection, persistent proxy/settings records and prior-phase traffic counters, fixture health through the actual proxy transport, incoming-proxy 407 rejection, and authenticated proxy traffic through the core's loopback listener. No arbitrary third-party proxy list is fetched or used.

The paired Core exec proof accesses port 8000 locally because boat does not reproduce Railway public TCP forwarding. The live gate must separately verify the scoped Railway TCP endpoint with owned endpoints and the same authentication constraints. The README version table is reconciled with the actual retained image pins; it does not claim an unverified source commit from a mutable upstream release tag.
