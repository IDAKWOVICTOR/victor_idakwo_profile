"""
Victor Idakwo, Professional Profile (Streamlit)
Geospatial Intelligence · Machine Learning · Environmental & Climate Prediction

Run locally:
    pip install -r requirements.txt
    streamlit run app.py
"""

import base64
from pathlib import Path

import streamlit as st

# --------------------------------------------------------------------------- #
# Config
# --------------------------------------------------------------------------- #
st.set_page_config(
    page_title="Victor Idakwo · Geospatial Intelligence, ML & Climate Prediction",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ASSETS = Path(__file__).parent / "assets"
MAPS = ASSETS / "maps"

LINKS = {
    "email": "idakwovicks@gmail.com",
    "github": "https://github.com/VictorIdakwo",
    "github2": "https://github.com/IDAKWOVICTOR",
    "linkedin": "https://www.linkedin.com/in/victor-idakwo-8a838a12a/",
    "scholar": "https://scholar.google.com/citations?user=LGI28NYAAAAJ&hl=en",
}


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def b64_image(path: Path) -> str:
    """Return a base64 data-URI for an image, or '' if missing."""
    if not path.exists():
        return ""
    mime = "jpeg" if path.suffix.lower() in (".jpg", ".jpeg") else "png"
    data = base64.b64encode(path.read_bytes()).decode()
    return f"data:image/{mime};base64,{data}"


def section_header(eyebrow: str, title: str):
    st.markdown(
        f"<div class='eyebrow'>{eyebrow}</div><h2 class='sec-h2'>{title}</h2>",
        unsafe_allow_html=True,
    )


# --------------------------------------------------------------------------- #
# Global styles
# --------------------------------------------------------------------------- #
st.markdown(
    """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

  :root{
    --bg:#0b1120; --card:#16213a; --card2:#1b2942; --line:#25344f;
    --text:#e6edf6; --muted:#9fb1cb; --faint:#6c7d99;
    --accent:#38bdf8; --accent2:#34d399; --accent3:#a78bfa; --warn:#fbbf24;
  }
  .stApp{
    background:
      radial-gradient(1200px 700px at 80% -10%, rgba(56,189,248,.12), transparent 60%),
      radial-gradient(1000px 600px at -10% 10%, rgba(52,211,153,.10), transparent 55%),
      #0b1120;
    color:var(--text);
  }
  html, body, [class*="css"]{ font-family:'Inter',sans-serif; }
  .block-container{ max-width:1120px; padding-top:1.4rem; padding-bottom:3rem; }
  #MainMenu, footer, header[data-testid="stHeader"]{ visibility:hidden; }

  h1,h2,h3,h4{ font-family:'Space Grotesk','Inter',sans-serif; color:var(--text); }
  a{ color:var(--accent); text-decoration:none; }
  a:hover{ text-decoration:underline; }

  .eyebrow{ text-transform:uppercase; letter-spacing:.18em; font-size:12px;
    font-weight:600; color:var(--accent); margin:6px 0 8px; }
  .sec-h2{ font-size:30px; margin:0 0 6px; }
  .lead{ color:var(--muted); font-size:16px; max-width:820px; }

  hr.div{ border:none; border-top:1px solid var(--line); margin:42px 0 30px; }

  /* hero */
  .hero-name{ font-family:'Space Grotesk'; font-weight:700; font-size:46px; line-height:1.1; margin:0; letter-spacing:-.02em; }
  .grad{ background:linear-gradient(100deg,var(--accent),var(--accent2) 55%,var(--accent3));
    -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent; }
  .role{ color:var(--muted); font-size:18px; font-weight:500; margin-top:12px; }
  .intro{ color:var(--muted); font-size:16px; margin-top:16px; }

  .avatar{ width:240px; height:240px; border-radius:50%; padding:6px;
    background:conic-gradient(from 140deg,var(--accent),var(--accent2),var(--accent3),var(--accent));
    box-shadow:0 18px 40px -18px rgba(0,0,0,.6); margin:0 auto; }
  .avatar img{ width:100%; height:100%; object-fit:cover; object-position:top center; border-radius:50%; border:4px solid var(--bg); display:block; }

  .pill-links{ display:flex; gap:10px; flex-wrap:wrap; margin-top:22px; }
  .pill{ display:inline-flex; align-items:center; gap:7px; padding:9px 17px; border-radius:999px;
    font-weight:600; font-size:13.5px; border:1px solid var(--line); color:var(--text); }
  .pill:hover{ border-color:var(--accent); color:var(--accent); text-decoration:none; }
  .pill.primary{ background:linear-gradient(100deg,var(--accent),var(--accent2)); color:#04121f; border:none; }

  /* stats */
  .stat{ background:linear-gradient(180deg,var(--card),var(--card2)); border:1px solid var(--line);
    border-radius:16px; padding:18px 20px; height:100%; }
  .stat .num{ font-family:'Space Grotesk'; font-size:28px; font-weight:700; }
  .stat .lbl{ color:var(--faint); font-size:13px; margin-top:2px; }

  /* cards */
  .card{ background:linear-gradient(180deg,var(--card),var(--card2)); border:1px solid var(--line);
    border-radius:16px; padding:24px; height:100%; }
  .card .ic{ font-size:26px; } .card h3{ font-size:18px; margin:12px 0 8px; }
  .card p{ color:var(--muted); font-size:14.5px; margin:0; }
  .card ul{ color:var(--muted); font-size:13.8px; padding-left:18px; margin:10px 0 0; }
  .card li{ margin:4px 0; }

  /* chips */
  .chip{ display:inline-block; background:#111a2e; border:1px solid var(--line); color:var(--muted);
    padding:6px 12px; border-radius:9px; font-size:12.8px; font-weight:500; margin:0 6px 8px 0; }
  .skill-h4{ font-family:'Space Grotesk'; font-size:13px; letter-spacing:.04em; color:var(--accent2);
    text-transform:uppercase; margin:0 0 10px; }

  /* projects */
  .proj{ background:linear-gradient(180deg,var(--card),var(--card2)); border:1px solid var(--line);
    border-radius:16px; padding:22px; height:100%; }
  .proj .ptag{ font-size:11.5px; font-weight:600; letter-spacing:.05em; text-transform:uppercase; color:var(--warn); }
  .proj h3{ font-size:18px; margin:8px 0 10px; }
  .proj p{ color:var(--muted); font-size:14px; margin:0 0 14px; }
  .tstk span{ font-size:11.5px; color:var(--faint); background:#111a2e; border:1px solid var(--line);
    padding:4px 9px; border-radius:7px; margin:0 6px 6px 0; display:inline-block; }
  .metric{ background:rgba(52,211,153,.08); border:1px solid rgba(52,211,153,.25); border-radius:10px;
    padding:8px 12px; display:inline-block; margin:0 10px 10px 0; }
  .metric b{ display:block; font-family:'Space Grotesk'; font-size:18px; color:var(--accent2); }
  .metric span{ font-size:11.5px; color:var(--muted); }

  /* timeline */
  .tl{ border-left:2px solid var(--line); margin-left:6px; padding-left:22px; }
  .tl-item{ position:relative; padding-bottom:26px; }
  .tl-item::before{ content:''; position:absolute; left:-29px; top:5px; width:12px; height:12px;
    border-radius:50%; background:var(--bg); border:3px solid var(--accent); }
  .tl-role{ font-family:'Space Grotesk'; font-weight:600; font-size:16.5px; }
  .tl-meta{ color:var(--accent2); font-size:13px; font-weight:500; margin:2px 0 3px; }
  .tl-date{ color:var(--faint); font-size:12.5px; }
  .tl-item p{ color:var(--muted); font-size:14px; margin:7px 0 0; }

  /* map gallery */
  .gal-tag{ font-size:12px; font-weight:600; color:var(--warn); text-transform:uppercase; letter-spacing:.05em; }
  .map-cap b{ font-family:'Space Grotesk'; font-size:13.5px; display:block; color:var(--text); }
  .map-cap span{ font-size:12px; color:var(--faint); }
  div[data-testid="stImage"] img{ border-radius:10px; border:1px solid var(--line); background:#fff; }

  /* edu */
  .edu{ padding:14px 0; border-bottom:1px dashed var(--line); }
  .edu h4{ margin:0; font-size:15.5px; } .edu .sub{ color:var(--muted); font-size:13.5px; }
  .edu .yr{ color:var(--faint); font-size:12.5px; }

  /* contact */
  .contact{ background:linear-gradient(120deg,var(--card2),var(--card)); border:1px solid var(--line);
    border-radius:22px; padding:40px; text-align:center; }
  .contact h2{ font-size:28px; margin:6px 0 0; }

  .stButton button{ background:#111a2e; color:var(--muted); border:1px solid var(--line);
    border-radius:9px; font-size:12.5px; padding:4px 12px; }
  .stButton button:hover{ border-color:var(--accent); color:var(--accent); }
  .foot{ text-align:center; color:var(--faint); font-size:13px; margin-top:40px; }
</style>
""",
    unsafe_allow_html=True,
)


# --------------------------------------------------------------------------- #
# HERO
# --------------------------------------------------------------------------- #
col_text, col_img = st.columns([1.5, 0.9], gap="large")

with col_text:
    st.markdown(
        "<div class='eyebrow'>Geospatial Intelligence · Machine Learning · Climate Prediction</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<h1 class='hero-name'>Victor Iko-ojo <span class='grad'>Idakwo</span></h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='role'>Geospatial Intelligence Expert · ML Engineer · "
        "Environmental &amp; Climate Prediction Specialist</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p class='intro'>I turn Earth Observation data into decisions. With 10+ years across "
        "public health, government, and academia, I build machine-learning systems that forecast "
        "climate-sensitive hazards, from cholera and malaria outbreaks to weather, heat-stress, "
        "and environmental vulnerability. I fuse satellite imagery, climate reanalysis, and "
        "geospatial intelligence into operational early-warning tools.</p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class='pill-links'>
          <a class='pill primary' href='#projects'>View Projects</a>
          <a class='pill' href='{LINKS["github"]}' target='_blank'>GitHub</a>
          <a class='pill' href='{LINKS["linkedin"]}' target='_blank'>LinkedIn</a>
          <a class='pill' href='{LINKS["scholar"]}' target='_blank'>Google Scholar</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_img:
    avatar = b64_image(ASSETS / "profile.jpg")
    if avatar:
        st.markdown(
            f"<div class='avatar'><img src='{avatar}'/></div>", unsafe_allow_html=True
        )

# stats
st.markdown("<div style='height:34px'></div>", unsafe_allow_html=True)
stats = [
    ("10+", "Years in GIS &amp; Data Science"),
    ("20+", "Geospatial / ML repositories"),
    ("150+", "Analysts &amp; enumerators trained"),
    ("National", "EOC decision support"),
]
for c, (num, lbl) in zip(st.columns(4), stats):
    c.markdown(
        f"<div class='stat'><div class='num'>{num}</div><div class='lbl'>{lbl}</div></div>",
        unsafe_allow_html=True,
    )


# --------------------------------------------------------------------------- #
# EXPERTISE
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
section_header("What I do", "Three intersecting disciplines")
st.markdown(
    "<p class='lead'>My work lives where geospatial intelligence, machine learning, and climate "
    "&amp; environmental science meet, building models that are spatial, predictive, and operational.</p>",
    unsafe_allow_html=True,
)

expertise = [
    ("🛰️", "Geospatial Intelligence",
     "Satellite &amp; aerial imagery analysis, spatial statistics, and Earth Observation at scale.",
     ["Google Earth Engine &amp; NASA POWER pipelines", "Remote sensing, classification &amp; change detection",
      "Spatial interpolation, hotspot &amp; risk surfaces", "Enterprise GIS: ArcGIS Pro, QGIS, PostGIS"]),
    ("🤖", "Machine Learning",
     "Predictive models from raw geodata to deployed, monitored decision tools.",
     ["XGBoost, Gradient Boosting, Random Forest, KNN", "Deep learning (ResNet / U-Net) on imagery",
      "Feature engineering from multi-source EO data", "ETL pipelines &amp; ML on Databricks"]),
    ("🌍", "Climate &amp; Environmental Prediction",
     "Climate-sensitive forecasting for public health and environmental vulnerability.",
     ["Climate-driven disease modeling (cholera, malaria)", "Climate vulnerability &amp; wealth mapping",
      "Flood, rainfall &amp; land-surface-temperature signals", "Early-warning &amp; emergency-response systems"]),
]
for c, (ic, title, desc, items) in zip(st.columns(3, gap="medium"), expertise):
    li = "".join(f"<li>{x}</li>" for x in items)
    c.markdown(
        f"<div class='card'><div class='ic'>{ic}</div><h3>{title}</h3>"
        f"<p>{desc}</p><ul>{li}</ul></div>",
        unsafe_allow_html=True,
    )


# --------------------------------------------------------------------------- #
# SKILLS
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
section_header("Toolbox", "Technical skills")

skills = {
    "GIS &amp; Remote Sensing": ["Google Earth Engine", "NASA POWER", "ArcGIS Pro", "ArcGIS Online",
                                 "QGIS", "PostGIS", "Survey123", "QField", "GeoODK"],
    "Programming &amp; Data Science": ["Python", "Flask", "R", "SQL", "PostgreSQL", "Databricks",
                                       "scikit-learn", "XGBoost", "PyTorch", "ETL Pipelines"],
    "ML &amp; Predictive Analytics": ["Disease Modeling", "Time-Series Forecasting", "Gradient Boosting",
                                      "Random Forest", "Deep Learning", "Geospatial ML", "Explainable AI"],
    "Cloud, Data &amp; Visualization": ["AWS (Lambda · Kinesis)", "Tableau", "ODK", "KoboToolbox",
                                        "Cloud Computing", "Web Development", "Cartography"],
}
sk_cols = st.columns(2, gap="large")
for i, (group, chips) in enumerate(skills.items()):
    html = f"<div class='skill-h4'>{group}</div>" + "".join(
        f"<span class='chip'>{c}</span>" for c in chips
    )
    sk_cols[i % 2].markdown(html, unsafe_allow_html=True)
    sk_cols[i % 2].markdown("<div style='height:18px'></div>", unsafe_allow_html=True)


# --------------------------------------------------------------------------- #
# PROJECTS
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
st.markdown("<a name='projects'></a>", unsafe_allow_html=True)
section_header("Selected work", "Climate &amp; environmental prediction projects")
st.markdown(
    "<p class='lead'>A focused selection of climate-, weather-, and environment-driven "
    "machine-learning projects. Most are open source on GitHub.</p>",
    unsafe_allow_html=True,
)


def project_card(tag, title, desc, stack, links, metrics=""):
    stk = "".join(f"<span>{s}</span>" for s in stack)
    lk = " &nbsp; ".join(f"<a href='{u}' target='_blank'>{t} ↗</a>" for t, u in links)
    return (
        f"<div class='proj'><div class='ptag'>{tag}</div><h3>{title}</h3>"
        f"<p>{desc}</p>{metrics}<div class='tstk'>{stk}</div>"
        f"<div style='font-size:13.5px;font-weight:600'>{lk}</div></div>"
    )


projects = [
    ("Climate-sensitive disease · Featured", "Cholera Predictive Mapping",
     "Ward- and pixel-level cholera risk for Nigeria fusing climate &amp; environmental drivers "
     "(rainfall, land-surface temperature, NDWI/NDVI, flood-risk index, built-up area and population "
     "density) into risk surfaces and seasonal forecasts supporting NCDC early warning.",
     ["Python", "XGBoost", "Google Earth Engine", "GeoPandas", "Flask"],
     [("Prediction System", "https://github.com/VictorIdakwo/Cholera-Prediction-System"),
      ("Web App", "https://github.com/VictorIdakwo/Cholera_Flask_App")],
     "<div><span class='metric'><b>0.94</b><span>Best ROC-AUC</span></span>"
     "<span class='metric'><b>23</b><span>Environmental features</span></span></div>"),
    ("Climate vulnerability · Deep learning", "EO &amp; AI for Poverty / Vulnerability",
     "Deep-learning system (ResNet-18, RGB+NIR) estimating Meta's Relative Wealth Index from "
     "Sentinel-2 / Landsat across 8 African countries, with a resolution–cost benchmark and "
     "explainable-AI vulnerability mapping. PhD companion project for Chalmers University.",
     ["PyTorch", "Google Earth Engine", "Sentinel-2", "Captum XAI", "GeoPandas"],
     [("Repository", "https://github.com/VictorIdakwo/EOAI_multidimentional_poverty")]),
    ("Climate-sensitive disease", "Integrated Malaria Case Prediction",
     "Operational malaria forecasting (v3) linking climate covariates (rainfall, temperature and "
     "humidity from Earth Observation feeds) to clinical case counts for early-warning analytics.",
     ["Python", "Jupyter", "NASA POWER", "ML", "Databricks"],
     [("Repository", "https://github.com/VictorIdakwo/Integrated-Malaria-Case-Prediction-v3")]),
    ("Climate &amp; energy · GeoAI", "GeoAI Solar Suitability &amp; Energy Potential",
     "Integrated GIS + GeoAI framework for renewable-energy resilience across Northern Nigeria "
     "(19 states + FCT): GHI-driven site suitability, U-Net panel detection, and state-level "
     "photovoltaic energy-potential and gap analysis.",
     ["Python", "U-Net", "NASA POWER", "AHP / Logistic Reg.", "GEE"],
     [("GitHub", "https://github.com/VictorIdakwo")]),
    ("Weather &amp; climate data", "Weather Data Portal &amp; OpenWeather Pipeline",
     "A weather-data portal plus a real-time pipeline ingesting the OpenWeather API into AWS and "
     "streaming into Databricks via Lambda &amp; Kinesis, the data backbone behind climate modeling.",
     ["Python", "AWS Lambda", "Kinesis", "Databricks", "APIs"],
     [("Portal", "https://github.com/VictorIdakwo/weather_data_portal"),
      ("Pipeline", "https://github.com/VictorIdakwo/openweather-data-pipeline")]),
    ("Heat &amp; environmental hazard", "Heat Index &amp; Seismic Prediction",
     "Heat-index analytics translating temperature &amp; humidity into human heat-stress metrics, "
     "and an ML experiment for seismic-event prediction, extending predictive hazard work across "
     "the Earth-system risk spectrum.",
     ["Python", "Climate Data", "ML", "Public Health"],
     [("Heat Index", "https://github.com/VictorIdakwo/eha_heat_index"),
      ("Seismic", "https://github.com/VictorIdakwo/seismic_predict")]),
]
rows = [projects[i:i + 2] for i in range(0, len(projects), 2)]
for row in rows:
    cols = st.columns(2, gap="medium")
    for c, p in zip(cols, row):
        metrics = p[6] if len(p) > 6 else ""
        c.markdown(project_card(p[0], p[1], p[2], p[3], p[4], metrics), unsafe_allow_html=True)
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)


# --------------------------------------------------------------------------- #
# MAP GALLERY  (Climate Vulnerability)
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
section_header("Climate vulnerability · Map outputs", "Mapping climate &amp; environmental vulnerability")
st.markdown(
    "<p class='lead'>Selected geospatial outputs from my climate-vulnerability work covering disease risk, "
    "socio-economic vulnerability, and the energy transition. Click a map to enlarge.</p>",
    unsafe_allow_html=True,
)


@st.dialog("Map detail", width="large")
def show_map(path: Path, title: str, sub: str):
    st.markdown(f"#### {title}")
    st.caption(sub)
    st.image(str(path), use_container_width=True)


def gallery(group_title, tag, repo, desc, items):
    repo_html = f" &nbsp; <a href='{repo}' target='_blank'>Repo ↗</a>" if repo else ""
    st.markdown(
        f"<div style='margin-top:30px'><h3 style='display:inline; font-size:20px'>{group_title}</h3>"
        f" &nbsp; <span class='gal-tag'>{tag}</span>{repo_html}</div>",
        unsafe_allow_html=True,
    )
    st.markdown(f"<p class='lead' style='margin-top:6px'>{desc}</p>", unsafe_allow_html=True)
    cols = st.columns(len(items), gap="medium")
    for col, (fname, title, sub) in zip(cols, items):
        path = MAPS / fname
        with col:
            if path.exists():
                st.image(str(path), use_container_width=True)
            st.markdown(
                f"<div class='map-cap'><b>{title}</b><span>{sub}</span></div>",
                unsafe_allow_html=True,
            )
            if path.exists():
                if st.button("🔍 Enlarge", key=f"btn_{fname}"):
                    show_map(path, title, sub)


gallery(
    "Climate-Driven Cholera Risk", "Borno &amp; Adamawa, Nigeria",
    "https://github.com/VictorIdakwo/Cholera-Prediction-System",
    "Ward- and pixel-level cholera risk modeled from 23 climate &amp; environmental drivers "
    "(rainfall, LST, NDWI/NDVI, flood-risk index, built-up area, population density), with seasonal "
    "and flood-conditioned scenarios and SHAP explainability.",
    [
        ("cholera_risk_map.png", "Predictive Risk Map", "Case rate + ward risk categories"),
        ("cholera_flood_risk.png", "Flood-Risk Scenario", "Flood-conditioned cholera risk"),
        ("cholera_seasonal_risk.png", "Seasonal Risk", "Dry vs rainy season contrast"),
        ("cholera_shap.png", "Model Explainability", "SHAP: environmental drivers"),
    ],
)

gallery(
    "Socio-Economic Vulnerability from Satellite Imagery", "8 African countries",
    "https://github.com/VictorIdakwo/EOAI_multidimentional_poverty",
    "Deep-learning estimation of Relative Wealth Index from Sentinel-2 / Landsat across Nigeria, "
    "Ethiopia, Kenya, Tanzania, Ghana, Malawi, Rwanda &amp; Uganda, interpolated to continuous "
    "vulnerability surfaces and made interpretable with explainable-AI.",
    [
        ("rwi_continental.png", "Continental RWI Surfaces", "Actual vs predicted wealth"),
        ("rwi_percountry.png", "Per-Country Dashboard", "Interpolated &amp; clipped surfaces"),
        ("rwi_explainability.png", "Explainability Dashboard", "Grad-CAM · Integrated Gradients"),
    ],
)

gallery(
    "Renewable Energy &amp; Climate Resilience", "Northern Nigeria · 19 states + FCT", "",
    "GeoAI solar-site suitability and photovoltaic energy-potential mapping that supports a "
    "climate-resilient energy transition through GHI-driven suitability modeling and satellite "
    "panel detection.",
    [
        ("solar_suitability.png", "Solar Site Suitability", "Continuous &amp; classified zones"),
        ("solar_output2.png", "Spatial Analysis", "Energy potential mapping"),
        ("solar_output3.png", "State Energy Potential", "Aggregation &amp; gap analysis"),
    ],
)


# --------------------------------------------------------------------------- #
# EXPERIENCE
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
section_header("Career", "Professional experience")

experience = [
    ("Associate Manager, GIS / Data Analytics", "eHealth Africa, Abuja, Nigeria", "Jul 2025 – Present",
     "Lead data systems for health &amp; emergency response. Build climate-sensitive disease models "
     "(malaria, cholera) on Databricks, apply Earth Observation via Google Earth Engine &amp; NASA POWER, "
     "and provide GIS/analytics support at the National Emergency Operation Center (EOC)."),
    ("Coordinator, Data Analytics", "eHealth Africa, Abuja, Nigeria", "Apr 2024 – Jun 2025",
     "Built Python-based malaria prediction models and AFP surveillance tools, developed a Flask "
     "application for NIPDs data harmonization, and delivered ML-based disease-modeling on Databricks."),
    ("Graduate Assistant", "University of Maiduguri, Borno State, Nigeria", "Jul 2020 – Dec 2025",
     "Taught spatial analysis, spatial statistics, spatial programming, GIS and Remote Sensing; "
     "conducted research in Urban &amp; Regional Planning and GIS applications."),
    ("Senior GIS Technical Consultant", "Taraba State GIS (TAGIS), Jalingo, Nigeria", "Jun 2022 – Dec 2023",
     "Developed GIS applications and geospatial databases, delivered spatial analysis for government "
     "decision-making, and ran GIS training workshops."),
    ("Senior GIS Analyst / Assistant Project Manager",
     "World Bank DLI-11.5 Property Records Programme, Taraba &amp; Imo State", "Jan 2020 – Jun 2022",
     "Trained 150+ enumerators and supervised 20+ GIS analysts; led field operations with ArcGIS "
     "Online, Survey123, Workforce, QField &amp; QGIS; managed QA and geospatial databases."),
    ("Earlier roles · GIS Specialist / Town Planner",
     "Ministry of Land &amp; Survey · DE-VicksGeospatial · FCDA Abuja", "Mar 2015 – Dec 2020",
     "Land-use schemes, satellite imagery classification, map digitization, 3D modeling, field "
     "surveys and GIS training across federal and state programmes."),
]
tl = "<div class='tl'>"
for role, meta, date, desc in experience:
    tl += (
        f"<div class='tl-item'><div class='tl-role'>{role}</div>"
        f"<div class='tl-meta'>{meta}</div><div class='tl-date'>{date}</div>"
        f"<p>{desc}</p></div>"
    )
tl += "</div>"
st.markdown(tl, unsafe_allow_html=True)


# --------------------------------------------------------------------------- #
# EDUCATION & CERTS
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
section_header("Background", "Education &amp; certifications")

edu_col, cert_col = st.columns([1.1, 0.9], gap="large")
education = [
    ("M.Sc. Urban &amp; Regional Planning (Planning Information Technology)",
     "Nasarawa State University, Keffi · Urban Informatics, GIS, Smart City Technologies", "2021 – 2026"),
    ("M.URP Urban &amp; Regional Planning (GIS Specialization)",
     "Modibbo Adama University, Yola · Urban Analytics, GIS, Remote Sensing", "2018 – 2025"),
    ("B.Tech Urban &amp; Regional Planning",
     "Abubakar Tafawa Balewa University, Bauchi · Planning, GIS, Regional Analytics", "2012 – 2017"),
]
with edu_col:
    for title, sub, yr in education:
        st.markdown(
            f"<div class='edu'><h4>{title}</h4><div class='sub'>{sub}</div>"
            f"<div class='yr'>{yr}</div></div>",
            unsafe_allow_html=True,
        )

with cert_col:
    certs = ["Remote Sensing &amp; Satellite Image Processing (EOS)",
             "Enterprise GIS w/ Postgres/PostGIS", "Geospatial &amp; Environmental Analysis (UC Davis)",
             "FOSS4G: QGIS 3 Desktop", "Prediction Maps w/ ArcGIS &amp; Logistic Regression",
             "Fundamentals of GIS (UC Davis)", "ArcGIS Pro (ESRI)"]
    st.markdown("<div class='skill-h4'>Certifications &amp; Training</div>", unsafe_allow_html=True)
    st.markdown("".join(f"<span class='chip'>{c}</span>" for c in certs), unsafe_allow_html=True)
    st.markdown("<div style='height:18px'></div><div class='skill-h4'>Memberships</div>", unsafe_allow_html=True)
    st.markdown(
        "".join(f"<span class='chip'>{m}</span>" for m in ["GEOSON", "SDSSN", "NITP", "TOPREC"]),
        unsafe_allow_html=True,
    )


# --------------------------------------------------------------------------- #
# CONTACT
# --------------------------------------------------------------------------- #
st.markdown("<hr class='div'/>", unsafe_allow_html=True)
st.markdown(
    f"""
    <div class='contact'>
      <div class='eyebrow'>Get in touch</div>
      <h2>Let's build climate-smart, geospatial AI</h2>
      <p class='lead' style='margin:14px auto 0'>Open to collaboration on Earth Observation,
      climate &amp; environmental prediction, and geospatial machine-learning systems for public
      health and resilience.</p>
      <div class='pill-links' style='justify-content:center; margin-top:24px'>
        <a class='pill primary' href='mailto:{LINKS["email"]}'>✉ {LINKS["email"]}</a>
        <a class='pill' href='{LINKS["linkedin"]}' target='_blank'>LinkedIn</a>
        <a class='pill' href='{LINKS["github"]}' target='_blank'>GitHub · VictorIdakwo</a>
        <a class='pill' href='{LINKS["github2"]}' target='_blank'>GitHub · IDAKWOVICTOR</a>
        <a class='pill' href='{LINKS["scholar"]}' target='_blank'>Google Scholar</a>
      </div>
      <p style='color:var(--faint); font-size:13px; margin-top:22px'>📍 Abuja, Nigeria · +234 816 322 5311</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    "<div class='foot'>© 2026 Victor Iko-ojo Idakwo · Geospatial Intelligence · "
    "Machine Learning · Climate Prediction</div>",
    unsafe_allow_html=True,
)
