#!/bin/bash
# Setup script for Car Fuel Efficiency Analysis
# ALY6020 Predictive Analytics - Week 2 Assignment

echo "=================================================="
echo "Setting up Python Environment"
echo "=================================================="

# Check Python version
echo -e "\nChecking Python version..."
python3 --version

# Create virtual environment
echo -e "\nCreating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo -e "\nActivating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo -e "\nUpgrading pip..."
pip install --upgrade pip

# Install required packages
echo -e "\nInstalling required packages..."
pip install -r requirements.txt

echo -e "\n=================================================="
echo "Setup Complete!"
echo "=================================================="
echo -e "\nTo activate the environment, run:"
echo "  source venv/bin/activate"
echo -e "\nTo start Jupyter Notebook, run:"
echo "  jupyter notebook"
echo -e "\nTo deactivate the environment, run:"
echo "  deactivate"
echo "=================================================="

