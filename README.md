# Predictive-dashboard
# AI-Powered Predictive Maintenance Dashboard

> Predicting engine failures before they happen using AI-powered monitoring and visualization.

---

# Overview

The AI-Powered Predictive Maintenance Dashboard is a machine learning-based project designed to monitor engine condition and estimate the Remaining Useful Life (RUL) of industrial engines.

The project was built to demonstrate how AI can help industries identify possible failures early and reduce unexpected downtime.

Using the NASA Turbofan Engine Degradation Dataset, the system analyzes engine behavior, predicts health condition, and displays the results through an interactive dashboard.

Instead of waiting for a machine to fail, predictive maintenance systems help industries take preventive action before major failures occur.

---

# Problem Statement

Industrial systems such as aircraft engines, turbines, and manufacturing equipment gradually degrade over time.

In many industries, maintenance is still performed only after a failure occurs or at fixed intervals, which can lead to unnecessary costs and unexpected breakdowns.

Unexpected failures may result in:

* Operational downtime
* Increased maintenance cost
* Resource wastage
* Reduced efficiency
* Safety risks

To address this issue, industries require smarter systems that can:

* Predict engine degradation
* Estimate remaining useful life
* Warn users before possible failure
* Visualize equipment condition clearly and efficiently

---

# Proposed Solution

Our project provides a simple and deployable predictive maintenance workflow that combines machine learning, backend APIs, and dashboard visualization.

The system was designed to simulate how industrial monitoring platforms can predict failures and assist maintenance teams.

The solution consists of:

* Remaining Useful Life (RUL) prediction
* Engine health monitoring
* Alert generation
* Interactive dashboard visualization
* Cloud deployment

---

# Key Features

## Predictive Maintenance Dashboard

* Interactive dashboard interface
* Multi-engine monitoring
* Real-time style visualization
* Health status monitoring

## Remaining Useful Life (RUL) Prediction

* Estimates operational cycles before failure
* Displays degradation trends
* Helps in maintenance planning

## Health Status Classification

The system classifies engines into:

* HEALTHY
* WARNING
* CRITICAL

based on engine condition.

## Visualization Components

* Engine health gauge
* RUL trend graph
* Sensor trend graph
* Maintenance alerts
* Engine selection dropdown

---

# Dataset Used

## NASA Turbofan Engine Degradation Dataset

The project uses the NASA Turbofan Engine Dataset, a benchmark dataset widely used in predictive maintenance research.

### Dataset Contains

* Multiple engine units
* Operational cycles
* Sensor readings
* Engine degradation patterns
* Failure progression behavior

### Purpose of Using the Dataset

The dataset helps simulate:

* Engine wear over time
* Failure prediction scenarios
* Remaining Useful Life estimation

---

# System Architecture

## Workflow

```text
NASA Turbofan Dataset
        ↓
Machine Learning Model
        ↓
Prediction Generation
        ↓
Supabase Storage / Backend Processing
        ↓
FastAPI Backend API
        ↓
Dash Frontend Dashboard
        ↓
Visualization & Alerts
```

---

# Technology Stack

## Frontend

* Dash
* Plotly
* Python

## Backend

* FastAPI
* Python

## Cloud & Deployment

* Render
* Supabase

## Data Processing

* Pandas

---

# Frontend Dashboard

The frontend dashboard was developed using Dash and Plotly to provide a clean and interactive monitoring interface.

The goal of the dashboard is to help users quickly understand engine condition through graphs, alerts, and visual indicators.

## Dashboard Components

### Engine Selector

Allows users to monitor different engines individually.

### Health Gauge

Displays engine health percentage visually.

### Remaining Useful Life Display

Shows estimated operational cycles remaining before possible failure.

### Status Indicator

Displays:

* HEALTHY
* WARNING
* CRITICAL

based on engine condition.

### Alert Section

Provides maintenance-related warning alerts.

### Trend Graphs

Includes:

* RUL trend visualization
* Sensor trend visualization

### Sensor Table

Displays simulated monitoring values for visualization purposes.

---

# Backend API

The backend was developed using FastAPI and acts as the communication layer between prediction data and the frontend dashboard.

It processes requests, returns prediction results, and enables smooth frontend integration.

## Backend Responsibilities

* Serve prediction results
* Handle API requests
* Process engine-related data
* Support frontend communication

## Example API Output

```json
{
  "engine_health": 48,
  "predicted_rul": 47.99,
  "status": "WARNING"
}
```

---

# Deployment

The project was deployed as separate frontend and backend services to simplify development and integration.

Both services are connected through APIs and work together as a complete predictive maintenance system.

---

# Frontend Deployment

The frontend dashboard was deployed separately using Render.

### Frontend Live Link

[Predictive Dashboard Frontend](https://predictive-dashboard-9hmw.onrender.com?utm_source=chatgpt.com)

The frontend handles:

* dashboard visualization
* graph rendering
* monitoring interface
* alert display

---

# Backend Deployment

The backend API was also deployed separately using Render.

### Backend Live Link

[Predictive Maintenance Backend API](https://predictive-maintenance-xzqx.onrender.com?utm_source=chatgpt.com)

The backend handles:

* prediction serving
* API communication
* engine data handling
* frontend integration

---

# Installation Instructions

## Requirements

* Python 3.10+
* pip

---

## Clone Repository

```bash
git clone <repository-link>
cd <project-folder>
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Backend

```bash
python app.py
```

---

## Run Frontend

```bash
python dashboard.py
```

---

## Open Dashboard

```text
http://127.0.0.1:8050
```

---

# Project Workflow

## Step 1 — Data Processing

NASA engine dataset is processed and analyzed.

## Step 2 — Prediction Generation

The model generates engine condition and Remaining Useful Life predictions.

## Step 3 — Backend Processing

Prediction data is served through backend APIs.

## Step 4 — Dashboard Visualization

Frontend dashboard fetches prediction data and visualizes engine status.

## Step 5 — Monitoring & Alerts

Users can monitor engine condition and view maintenance alerts.

---

# Repository Structure

The project repositories are maintained separately for frontend and backend development.

## Frontend Repository

Includes:

* Dashboard implementation
* UI design
* Visualization logic
* Deployment configuration

## Backend Repository

Includes:

* FastAPI backend
* Prediction handling
* Data serving
* Supabase integration

This separation helped simplify collaborative development and deployment.

---

# Challenges Faced

While building the project, several practical challenges were encountered during development and deployment:

* Frontend-backend integration
* API deployment handling
* Cloud deployment setup
* Dashboard responsiveness
* Render deployment configuration
* Data visualization tuning

These challenges improved our understanding of deployment workflows, APIs, and dashboard-based application development.

---

# Learning Outcomes

This project provided hands-on experience in building and deploying a complete software solution.

Through this project, we gained practical understanding in:

* Predictive maintenance concepts
* API integration
* Dashboard development
* Cloud deployment
* Frontend-backend communication
* Data visualization
* Collaborative software development

---

# Future Scope

Potential future improvements include:

* Real-time sensor integration
* Live telemetry streaming
* Advanced anomaly detection
* Improved machine learning models
* Fleet-level analytics
* IoT integration
* Automated maintenance scheduling

---

# Conclusion

The AI-Powered Predictive Maintenance Dashboard demonstrates a complete end-to-end predictive maintenance workflow using machine learning, backend APIs, and interactive visualization.

The project successfully shows how AI-based systems can assist in monitoring industrial equipment and predicting failures before they occur.

The final system combines:

* Machine learning concepts
* Backend APIs
* Dashboard visualization
* Cloud deployment
* Interactive monitoring

to create a functional predictive maintenance prototype.

---

# Team Contribution

## Frontend Development

* Dashboard UI
* Graph visualization
* API integration
* Frontend deployment

## Backend Development

* FastAPI backend
* Prediction serving
* Supabase integration
* Backend deployment

## Overall Collaboration

* System integration
* Testing and debugging
* Deployment setup
* Dashboard refinement
* Presentation preparation
* Documentation writing

---

# Demo Video

The demo video explains:

* Problem statement
* System workflow
* Technologies used
* Dashboard features
* Live demonstration
* Deployment

---

# Final Note

This project was built with the goal of creating a practical and deployable predictive maintenance prototype rather than an overly complex research system.

The focus was placed on:

* functionality
* deployment
* integration
* visualization
* usability

The final system demonstrates how machine learning predictions, backend APIs, cloud deployment, and dashboard visualization can work together to create an end-to-end predictive maintenance workflow.

The project also provided valuable hands-on experience in collaborative software development, deployment, debugging, and system integration.
