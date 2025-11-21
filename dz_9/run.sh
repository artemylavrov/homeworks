#!/bin/bash

if [ ! -d "output" ]; then
    echo "Creating output folder"
    mkdir -p output
    chmod 777 output
fi

echo "Building Docker image"
docker build -t mass-spec-joins . || {
    exit 1
}

# запускаем контейнер с volumaми
docker run --rm \
  -v "$(pwd)/input:/input:ro" \
  -v "$(pwd)/output:/output" \
  mass-spec-joins

echo "Output files saved in ./output/:"
ls -lh output/

