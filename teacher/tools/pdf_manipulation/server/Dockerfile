FROM debian:12.12-slim
ARG LIBREOFFICE_VERSION=4:7.4.7-1+deb12u14
RUN apt-get update && apt-get install -y --no-install-recommends libreoffice-writer=${LIBREOFFICE_VERSION} libreoffice-calc=${LIBREOFFICE_VERSION} libreoffice-impress=${LIBREOFFICE_VERSION} fonts-liberation=1:1.07.4-11 fonts-dejavu-core=2.37-6 && rm -rf /var/lib/apt/lists/*
RUN useradd -u 1000 -m converter
COPY entrypoint.sh /opt/entrypoint.sh
RUN chmod 755 /opt/entrypoint.sh
USER 1000:1000
ENV HOME=/tmp
WORKDIR /tmp
ENTRYPOINT ["/opt/entrypoint.sh"]
