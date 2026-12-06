# Flask Input Processor Skeleton

A minimal Flask app: an HTML form with 4 fields (2 numbers, 2 texts). On submit,
the Python backend processes the inputs (sum, product, concatenation, uppercase)
and renders the results on the page.

## Run

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in a browser.

## Structure

- `app.py` — Flask routes and the `process_inputs` operation logic
- `templates/index.html` — form UI and results rendering (Jinja2)
- `requirements.txt` — dependencies
