# Sculta HTTP server, built with Blood. Not yet built on a test machine.
FROM debian:trixie-slim AS builder
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates clang curl lld libc6-dev python3
RUN set -eu; \
    ver=0.0.26; \
    case "$(uname -m)" in \
      x86_64) host=linux-x86_64; sum=48d8559540831112ae35d5699db990eec5176566eee8e3ac29505fd34e62c1e6 ;; \
      aarch64) host=linux-arm64; sum=5dfb7513c951b806aa32caf6c2bfedefd07e509571634624f5f27062ad219870 ;; \
      *) echo "no Blood release for $(uname -m)" >&2; exit 1 ;; \
    esac; \
    curl -fsSL "https://github.com/anomalyco/blood/releases/download/v$ver/blood-$ver-$host.tar.gz" -o /tmp/blood.tar.gz; \
    echo "$sum  /tmp/blood.tar.gz" | sha256sum -c -; \
    mkdir -p /opt/blood; tar -xzf /tmp/blood.tar.gz -C /opt/blood; rm /tmp/blood.tar.gz
WORKDIR /src
COPY package.blood ./
COPY src ./src
COPY grammar ./grammar
COPY scripts ./scripts
RUN BLOOD=/opt/blood/blood BLOOD_CC=/usr/bin/clang SCULTA_PROGRAMS=sculta SCULTA_INSTALL_DIR=/out sh scripts/install.sh

FROM debian:trixie-slim
COPY --from=builder /out/sculta /usr/local/bin/sculta
# The server has no authentication. It listens on all interfaces of the container, which Docker needs,
# so publish the port on this computer only:
#   docker run --rm -p 127.0.0.1:8080:8080 sculta
# Behind a reverse proxy, name the public host with -e SCULTA_ALLOW_HOSTS=cad.example.com
ENV SCULTA_BIND=0.0.0.0:8080
EXPOSE 8080
USER nobody
ENTRYPOINT ["/usr/local/bin/sculta", "serve"]
