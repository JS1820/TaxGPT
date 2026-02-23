#!/bin/bash
# Run TaxGPT Streamlit app
cd "$(dirname "$0")"
if [ ! -d ".venv" ]; then
  echo "Creating virtual environment..."
  python3 -m venv .venv
fi
. .venv/bin/activate
pip install -q -r requirements.txt
# Use 8508 to avoid conflict with other Streamlit instances
PORT=8508
echo "Starting TaxGPT at http://localhost:$PORT"
streamlit run app_ui.py --server.port $PORT
