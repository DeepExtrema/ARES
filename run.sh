#!/bin/bash
# Run a Python script in the virtual environment
cd "$(dirname "$0")"
source venv/bin/activate
python "$@"

