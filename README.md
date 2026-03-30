# KMeans Visualization

This is a Python project that simulates and visualizes the **KMeans clustering algorithm**.  
Points and centroids are displayed in real-time, and lines show how points are reassigned to centroids.

## Features

- Random generation of 2D points
- Random selection of initial centroids
- Interactive visualization with Matplotlib:
  - Points colored according to their cluster
  - Centroids represented as colored squares
  - Lines showing cluster changes for each point
- Step-by-step simulation of the KMeans algorithm

## Important Files

- `main.py` – main entry point of the application
- `KMeans.py` – KMeans algorithm implementation
- `Draw.py` – functions for visualizing points and centroids

## Requirements

- Python 3.x
- Matplotlib

Install Matplotlib (if not already installed):

```bash
pip install matplotlib
