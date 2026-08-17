# Interactive Sieve of Eratosthenes

A classroom-friendly Streamlit visualization of the Sieve of Eratosthenes.

## Features

- Step through one prime at a time.
- Each processed prime receives its own color.
- Composite cells show multiple color bands when they have multiple processed prime divisors.
  - `6` shows colors for `2` and `3`.
  - `30` shows colors for `2`, `3`, and `5`.
- Optional toggle to show all primes in grey and bold.
- Adjustable maximum number and grid width.
- Run one step at a time or complete the full visualization.

## Run locally

1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run app.py
```

Streamlit will open the app in your browser.

## Deploy with Streamlit Community Cloud

1. Put these files in a GitHub repository.
2. In Streamlit Community Cloud, create a new app from that repository.
3. Select `app.py` as the entry point.
4. Deploy.

Then share the generated URL with teachers or students.

## Architecture

- `sieve_logic.py`: pure Python sieve state and stepping logic.
- `app.py`: Streamlit interface and HTML/CSS rendering.
- `requirements.txt`: dependency list.

Separating the logic from the interface makes it easier to reuse the same sieve engine later in a notebook, desktop app, or another web frontend.
