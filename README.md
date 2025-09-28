# API Tests for OpenWeatherMap Current Weather

This repository contains automated tests for validating the Current Weather Data endpoint of the OpenWeatherMap API using pytest and requests.

## Features

- Positive tests for valid city requests (correct response, JSON structure).  
- Negative tests for invalid inputs (wrong city names, missing/invalid API key).  

## Running Tests

Run all tests with:
```bash
pytest -v
```

Run a specific test with:
```bash
pytest -v -k "test_valid_city"
```

## Notes

 - Make sure to set your API key before running the tests.
