# Module Contracts

## Project: Movie Recommendation System

This document defines the common communication rules between different modules of the project.

## 1. Data Preprocessing Module

**Owner:** Member 1 — Jalkiran

**Input:**
- `movies.csv`
- `ratings.csv`

**Expected Output:**

`movies_df`:
- `movieId`
- `title`
- `genres` — list of lowercase, non-duplicate genre strings.

Example: `["animation", "comedy"]`

`ratings_df`:
- `movieId`
- `avg_rating`
- `rating_count`

Each movie should have its average rating and total rating count.

## 2. Recommendation Engine

**Owner:** Member 2 — Krishna Gupta

**Input:**
- Cleaned movie dataset.
- Cleaned ratings dataset.
- Movie ID or search query.

**Expected Output:**
- Movie ID
- Movie title
- Genres
- Recommendation score

Exact output format will be confirmed with the recommendation engine owner.

## 3. System Integration Module

**Owner:** Member 3 — Aashi Sharma

**Responsibilities:**
- Maintain common input and output formats.
- Connect preprocessing and recommendation modules.
- Provide a central recommendation service.
- Maintain consistency between modules.
- Verify compatibility between module functions.
- Handle integration and service-level testing.

## 4. Frontend Module

**Owner:** Member 4 — Amiksha

**Input:**
- Functions from the recommendation service.

**Expected Output:**
- Interactive Streamlit application.

## 5. General Rules

- Use consistent column names and data types.
- Return structured data wherever possible.
- Handle invalid inputs and empty results.
- Discuss changes to shared interfaces before implementation.
- Test individual modules before integration.
- Coordinate integration testing after modules are connected.
