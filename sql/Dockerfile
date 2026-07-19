FROM mysql:lts-oracle

ENV MYSQL_ROOT_PASSWORD=root
ENV MYSQL_DATABASE=flask_db

COPY init.sql /docker-entrypoint-initdb.d/

EXPOSE 3306
