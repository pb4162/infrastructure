FROM traefik:v3.7.14

ARG PLUGIN_MODULE=github.com/maxlerebourg/crowdsec-bouncer-traefik-plugin
ARG PLUGIN_GIT_REPO=https://github.com/maxlerebourg/crowdsec-bouncer-traefik-plugin.git
ARG PLUGIN_GIT_BRANCH=main

RUN apk add --update git && \
    git clone ${PLUGIN_GIT_REPO} /plugins-local/src/${PLUGIN_MODULE} \
      --depth 1 --single-branch --branch ${PLUGIN_GIT_BRANCH} && \
      apk del git && \
      apk cache clean
