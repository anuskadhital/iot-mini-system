# IoT Mini Energy Monitoring System

## Overview
This project simulates a distributed IoT energy monitoring system using FastAPI and Python.  
It mimics multiple devices sending real-time energy usage data to a backend server.

## Features
- FastAPI backend for receiving IoT data
- Multithreaded Python simulator (20 devices)
- Random energy generation (0–100)
- Real-time HTTP POST requests
- Basic distributed system architecture

## Tech Stack
- Python
- FastAPI
- Requests
- Uvicorn
- Threading

## How to Run

### 1. Start the server
```bash
python3 -m uvicorn main:app --reload