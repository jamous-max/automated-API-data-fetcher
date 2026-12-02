# Automated API Data Fetcher (V1)

## Overview

Python automation project that fetches data from an API, cleans it, and saves it to a file.  
The pipeline runs automatically and processes data without needing to watch it manually.

This project is a learning project to practice working with APIs, cleaning data, and organizing a Python automation pipeline.

## What this project does

- Fetches data from a given API endpoint  
- Cleans and validates the data according to rules in the config  
- Saves the cleaned data to the output folder  
- Works end-to-end as a modular pipeline  

## Project Structure

- output/ — folder where cleaned data is saved  
- src/config.py — stores paths, API info, and settings  
- src/fetch_data.py — fetches data from the API  
- src/clean_data.py — validates and cleans data  
- src/launcher.py — controls the flow of the pipeline  
- src/main.py — starts the pipeline program  

## How to run the project

1. Make sure Python is installed  
2. Run the program 
3. The pipeline will fetch data, clean it, and save the output to the output folder

## Notes

- The data may be empty depending on which API is used  
- This is **V1** — the first working version of the pipeline  
- The API in the config is just an example for testing (Open-Meteo). You can replace it with any API later.  
- Future versions will include multiple APIs, CSV export, reporting, and scheduling  

Last updated: February 2026

## Copyright and usage

Copyright (c) 2026 Ola Jamous (GitHub: @jamous-max). All rights reserved. See [LICENSE](LICENSE).
