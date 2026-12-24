FROM ghcr.io/headlamp-k8s/headlamp-plugin-flux:v0.7.0 AS plugin-flux-src

FROM ghcr.io/naval-group/headlamp-kubevirt:0.3.1 AS plugin-kubevirt-src

# main
FROM ghcr.io/headlamp-k8s/headlamp:v0.47.0 AS base

USER root

RUN mkdir -p /headlamp/static-plugins

COPY --from=plugin-flux-src /plugins/ /headlamp/static-plugins

COPY --from=plugin-kubevirt-src /plugins /headlamp/static-plugins

RUN chown -R 100:101 /headlamp/

USER 100
