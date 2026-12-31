# World Capital Finder

Coding by Patrick. Type a country, province or state and see its capital, its flag and its place on a globe. Countries also show their nationality.

## Run it on your computer

```
pip install -r requirements.txt
streamlit run app.py
```

## Files

- `app.py` is the Streamlit app. Streamlit Community Cloud starts this file.
- `requirements.txt` lists the Python package to install.
- `index.html` is the page: the search, the answers and the globe.
- `places.json` holds the countries, provinces, capitals and nationalities.
- `flags.webp` holds the flags.
- `world-110m.json` and `world-50m.json` hold the map.
- `d3.min.js` and `topojson-client.min.js` draw the globe.

## Credits

Data from world-countries (ODbL), GeoNames (CC BY 4.0) and Natural Earth, with corrections by hand. The globe uses D3 and TopoJSON Client (both ISC licence).
