# E-Commerce Multi-Agent Chatbot

## Overview

This project implements a stateful multi-agent e-commerce customer support chatbot using:

* LangGraph
* LangChain
* SQLite
* Faker

The chatbot supports:

* Order Status Queries
* Product Queries
* Returns & Refunds
* Product Recommendations
* Conversation Memory
* Escalation Handling
* Evaluation Framework
* Local Tracing



# Architecture

Intent Classifier
↓
Order Status Agent

Product Query Agent

Returns Agent

Recommendation Agent

↓
Response Composer
↓
Memory Update Node
↓
End

Fallback Node handles escalation and unknown intents.


# Project Structure

agents/
database/
graph/
prompts/
observability/
evals/
tests/

agent.py
ecommerce.db
Dockerfile
docker-compose.yml
requirements.txt


# Installation

Create virtual environment:

python -m venv venv

Activate:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt


# Database Setup

Create database:

python database/seed_db.py

Verify database:

python database/verify_db.py


# Run Chatbot

python agent.py

Example:

You: track my order

Bot: Your order O0025 is shipped.


# Run Evaluation

python -m evals.run_evaluation

Expected:

Accuracy: 100%


# Verify Project

python tests/verify_project.py


# Docker

Build:

docker build -t ecommerce-agent .


Run:

docker run -it ecommerce-agent




# Features

## Order Status Agent

* Processing Orders
* Shipped Orders
* Delivered Orders
* Cancelled Orders

## Product Query Agent

* Price Lookup
* Stock Check
* Product Details
* Fuzzy Matching

## Returns Agent

* Refund Tracking
* Return Eligibility
* Return Initiation

## Recommendation Agent

* History Based Recommendations
* Category Filtering
* Budget Filtering

## Memory

Stores:

* order_id
* product_id
* return_id

inside follow_up_context.

Supports follow-up questions such as:

Can I return it?

without requiring the user to repeat the order ID.


# Evaluation

The evaluation suite contains:

* 25 Intent Classification Examples
* Automated Accuracy Scoring

Located in:

evals/


# Tracing

All node executions generate trace logs.

Stored in:

observability/traces/

Trace metadata includes:

* intent
* customer_id
* environment
* escalated


