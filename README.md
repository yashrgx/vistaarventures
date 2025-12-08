## Vistaar Ventures

Static marketing site + FastAPI backend with contact/quote capture.

### Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Notes
- Tables auto-create on startup (SQLite at `vistaarventures.db` by default).
- Contact/quote form posts to `/contact-us` and saves enquiries.
- Static product detail pages live under `/products/<slug>` (turmeric, cumin, handicrafts, leather-wallets, toys, custom-sourcing, tshirts-clothes, artificial-jewellery) and link back to the contact form with the product prefilled.
