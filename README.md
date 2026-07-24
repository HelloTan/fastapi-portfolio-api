<div align="center">

# Portfolio API

### A simple, clean FastAPI service for portfolio information

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

</div>

## Overview

A lightweight API that serves a developer profile and featured projects. It is deliberately small, readable, and ready to extend with a database or CMS later.

## Features

- Portfolio profile endpoint
- Featured project list
- Health-check endpoint for deployments
- Interactive API documentation from FastAPI

## Quick start

```bash
git clone https://github.com/HelloTan/fastapi-portfolio-api.git
cd fastapi-portfolio-api
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies and run the server:

```bash
pip install -r requirements.txt
fastapi dev main.py
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore the API.

## Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message and docs link |
| `GET` | `/health` | Service health status |
| `GET` | `/api/profile` | Developer profile |
| `GET` | `/api/projects` | Featured projects |

## Project structure

```text
.
├── main.py             # FastAPI application and API endpoints
├── requirements.txt    # Python dependencies
└── .gitignore
```

## License

This project is available for personal and educational use.
