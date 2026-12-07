FROM ghcr.io/headlamp-k8s/headlamp-plugin-flux:v0.7.0 AS plugin-src

# main
FROM ghcr.io/headlamp-k8s/headlamp:v0.45.0 AS base

USER root

RUN mkdir -p /headlamp/static-plugins

COPY --from=plugin-src /plugins/ /headlamp/static-plugins

RUN chown -R 100:101 /headlamp/

USER 100
