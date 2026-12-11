FROM debian:bookworm-slim

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      apache2 \
      libapache2-mod-wsgi-py3 \
      python3 \
      python3-pip && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /var/www/app

COPY requirements.txt .
RUN pip3 install --no-cache-dir --break-system-packages -r requirements.txt

COPY app.py app.wsgi .
COPY templates ./templates
COPY apache-flask.conf /etc/apache2/sites-available/apache-flask.conf
RUN a2dissite 000-default.conf && a2ensite apache-flask.conf && a2enmod wsgi

EXPOSE 80
CMD ["bash", "-c", "source /etc/apache2/envvars && exec apache2 -D FOREGROUND"]

  