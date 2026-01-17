# Mini Decision Engine API

A rule-based decision and scoring engine built with FastAPI.  
The system evaluates structured input attributes and returns a deterministic,
explainable decision (`APPROVE`, `REVIEW`, or `REJECT`).

This project focuses on correctness, clarity, and separation of concerns rather
than framework-heavy or CRUD-centric design.

---

## Features

- Rule-based decision engine (no hardcoded if-else logic)
- Mandatory rejection (hard rules) + weighted scoring rules
- Deterministic and explainable decisions
- SQLite persistence using SQLAlchemy
- REST API with automatic Swagger documentation

---

## Tech Stack

- Python 3.10+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

---

## Setup

### 1. Clone the repository
```bash
git clone <repo-url>
cd mini-decision-engine
