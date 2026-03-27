#!/bin/bash

echo "Starting..."

python ingest.py dataset.csv
python preprocess.py
python analytics.py
python visualize.py
python cluster.py

echo "Done"