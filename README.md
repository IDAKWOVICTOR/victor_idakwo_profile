# Victor Idakwo — Professional Profile

A professional profile for Victor Iko-ojo Idakwo as a
**Geospatial Intelligence, Machine Learning, and Environmental & Climate Prediction** expert.

Comes in **two forms** — a Streamlit app (interactive) and a static HTML page.

## Files
- `app.py` — **Streamlit app** (interactive, click-to-enlarge map gallery)
- `index.html` — static one-page version (CSS + JS inline, fully self-contained)
- `requirements.txt` — Python dependencies for the Streamlit app
- `.streamlit/config.toml` — dark theme config
- `assets/profile.jpg` — profile photo
- `assets/maps/` — climate-vulnerability map outputs (cholera, RWI, solar)

## Run the Streamlit app
```bash
pip install -r requirements.txt
streamlit run app.py
```
Opens at <http://localhost:8501>.

## Deploy the Streamlit app (free)
1. Push this folder to a GitHub repo.
2. Go to <https://share.streamlit.io> → **New app**.
3. Pick the repo, branch, and `app.py` as the entry point → **Deploy**.
4. You get a public `https://<your-app>.streamlit.app` URL.

## Or use the static HTML version
Just open `index.html` in any browser. To publish free on GitHub Pages:
push the files, then **Settings → Pages → Source: main / root**. Live at
`https://victoridakwo.github.io/<repo>/`.

## Featured climate / environmental projects
- **Cholera Predictive Mapping** — climate-driven ward/pixel risk (Borno & Adamawa)
- **EO & AI for Poverty / Vulnerability** — RWI from satellite imagery, 8 African countries (Chalmers PhD)
- **GeoAI Solar Suitability** — renewable-energy resilience, Northern Nigeria
- **Integrated Malaria Case Prediction v3**
- **Weather Data Portal** + **OpenWeather Data Pipeline** (AWS → Databricks)
- **Heat Index Analytics** & **Seismic Prediction**

## Updating
- **Streamlit:** edit the data lists near the top of each section in `app.py`.
- **HTML:** edit `index.html` directly.
- **Photo:** replace `assets/profile.jpg` (square images look best).
- **Maps:** drop PNGs into `assets/maps/` and reference them in the gallery.
