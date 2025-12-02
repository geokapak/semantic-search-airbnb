# Semantic Search on Airbnb Reviews

This project implements a semantic search engine for Airbnb reviews.
The user provides a natural language query and the system returns the most relevant reviews based on meaning rather than exact keyword matching.

## Overview

The system converts review text into vector embeddings using a transformer model and performs similarity search with a FAISS index.
A FastAPI application exposes an endpoint that allows natural language queries such as:

- quiet place near the beach
- close to public transport
- good for families

The API returns the reviews that best match the semantic meaning of each query.

## Technologies Used

- Python
- Sentence Transformers
- FAISS
- FastAPI
- Uvicorn
- Pandas
- PyArrow
- Rich

## Project Structure

semantic-search
    data
    src
    app
    notebooks
    requirements.txt
    README.md

The data folder contains the cleaned reviews, the embeddings and the FAISS index used by the API.

## Local Setup

Create and activate a virtual environment

python -m venv venv
venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

Run the API

uvicorn app.main:app --reload

The server will start at

http://127.0.0.1:8000

Test the search endpoint

http://127.0.0.1:8000/search?query=quiet place near the beach&k=5

## Example Output

{
    "rank": 1,
    "review": "Nice and quiet place close to the beach with great surroundings."
}

## How It Works

- Clean and preprocess review text
- Generate embeddings with a transformer model
- Load embeddings into a FAISS index
- Perform similarity search based on vector distance
- Serve results through a FastAPI endpoint

## Notebooks

The notebooks folder contains:
- data cleaning
- embedding creation
- FAISS index building
- testing

These notebooks generate the files used by the API.

## Domain

- AI Engineering
- Natural Language Processing
- Information Retrieval
- Vector Search Systems

## Future Improvements

- Add metadata in search results
- Test different embedding models
- Add a simple front end with Streamlit
- Deploy to a cloud environment
