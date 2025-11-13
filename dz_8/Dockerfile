FROM r-base:4.3.1

RUN apt-get update && apt-get install -y \
    libxml2-dev \
    libcurl4-openssl-dev \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

RUN R -e "install.packages('readxl')"

WORKDIR /app

COPY main.R /app/

# Вообще можно через VOLUME, но так как в задании не указано, то делаем так
COPY common/ /app/common/

RUN mkdir -p /output

CMD ["Rscript", "/app/main.R"]
