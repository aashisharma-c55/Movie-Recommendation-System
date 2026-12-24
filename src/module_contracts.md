# Module Contracts

## Project: Movie Recommendation System

This document defines the common communication rules between different modules of the project.

## 1. Data Preprocessing Module

**Owner:** Member 1 — Jalkiran

**Input:**
- `movies.csv`
- `ratings.csv`

**Expected Output:**
- `movies_df`
- `ratings_df`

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

## 3. System Integration Module

**Owner:** Member 3 — Aashi Sharma

**Responsibilities:**
- Maintain common input and output formats.
- Connect preprocessing and recommendation modules.
- Provide a central recommendation service.
- Maintain consistency between modules.

## 4. Frontend Module

**Owner:** Member 4 — Amiksha

**Input:**
- Functions from the recommendation service.

**Expected Output:**
- Interactive Streamlit application.

## 5. General Rules

- Use consistent function names and parameters.
- Return structured data wherever possible.
- Handle invalid inputs and empty results.
- Discuss changes to shared interfaces before implementation.
- Test modules before integration.

**Note:** Exact function names and signatures will be finalized after discussion with the respective module owners.
