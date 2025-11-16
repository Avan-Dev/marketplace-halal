# Marketplace Produk Halal Indonesia (Web Semantik)

## Setup
1. Buat virtual env (opsional):
   - python -m venv venv
   - Windows: .\venv\Scripts\Activate
   - mac/linux: source venv/bin/activate

2. Install dependencies:
   python -m pip install -r requirements.txt

## Generate RDF (opsional)
Jalankan:
   python ontologi_halal.py
Ini akan membuat file data/halal_data.rdf

## Jalankan Streamlit
   python -m streamlit run app.py

Buka http://localhost:8501
