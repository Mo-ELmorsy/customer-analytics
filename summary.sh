#!/bin/bash

echo "Starting pipeline..."

python ingest.py dataset.csv

echo "Saving results..."

mkdir -p results
cp *.csv results/
cp *.txt results/
cp *.png results/

echo "Done"