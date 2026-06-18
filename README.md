# AI Powered Dockerfile Generator

A simple AI-powered DevOps tool that generates Dockerfiles using Large Language Models (LLMs).

## Features

* Generate Dockerfiles from programming language input
* Hosted LLM support using Gemini API
* Local LLM support using Ollama + Llama 3.2
* Demonstrates Prompt Engineering concepts
* Compare hosted and local AI deployments

## Technologies Used

* Python
* Gemini API
* Ollama
* Llama 3.2
* Docker

## Project Structure

* generate_dockerfile_gemini.py
* generate_dockerfile_ollama.py

## Example

Input:

python

Output:

FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]

## Learning Outcomes

* Prompt Engineering
* Hosted vs Local LLMs
* AI-assisted DevOps workflows
* API-based AI integration
* Local AI inference using Ollama
