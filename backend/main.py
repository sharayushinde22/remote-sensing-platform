from fastapi import FastAPI, Query
import ee

# Initialize FastAPI
app = FastAPI()

# Initialize Earth Engine with your service account
service_account = "gee-backend-sa@major-gee-project.iam.gserviceaccount.com"
key_path = r"C:\gee-keys\gee-key.json"

credentials = ee.ServiceAccountCredentials(service_account, key_path)
ee.Initialize(credentials)


# Root endpoint (sanity check)
@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}


# Sentinel quick info
@app.get("/sentinel")
def get_sentinel():
    image = ee.ImageCollection("COPERNICUS/S2").first()
    info = image.getInfo()
    return {
        "id": info["id"],
        "bands": [b["id"] for b in info["bands"]]
    }


# NDVI endpoint
@app.get("/ndvi")
def get_ndvi(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude"),
    start: str = Query(..., description="Start date (YYYY-MM-DD)"),
    end: str = Query(..., description="End date (YYYY-MM-DD)")
):
    # Define point
    point = ee.Geometry.Point(lon, lat)

    # Get Sentinel-2 SR images for the time range
    collection = (
        ee.ImageCollection("COPERNICUS/S2_SR")
        .filterBounds(point)
        .filterDate(start, end)
        .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 20))
    )

    image = collection.first()

    if image is None:
        return {"error": "No image found for given location and date range"}

    # Compute NDVI
    ndvi = image.normalizedDifference(["B8", "B4"]).rename("NDVI")

    # Reduce region
    mean_dict = ndvi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point,
        scale=10
    ).getInfo()

    return {
        "mean_ndvi": mean_dict.get("NDVI"),
        "image_id": image.getInfo().get("id")
    }


# NDWI endpoint
@app.get("/ndwi")
def get_ndwi(
    lat: float = Query(...),
    lon: float = Query(...),
    start: str = Query(...),
    end: str = Query(...)
):
    point = ee.Geometry.Point(lon, lat)
    coll = (
        ee.ImageCollection("COPERNICUS/S2_SR")
        .filterBounds(point)
        .filterDate(start, end)
        .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 20))
    )
    img = coll.first()

    if img is None:
        return {"error": "No image found for given parameters"}

    ndwi = img.normalizedDifference(["B3", "B8"]).rename("NDWI")
    mean = ndwi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point,
        scale=10
    ).getInfo()

    return {
        "mean_ndwi": mean.get("NDWI") if mean else None,
        "image_id": img.getInfo().get("id")
    }


# NDBI endpoint
@app.get("/ndbi")
def get_ndbi(
    lat: float = Query(...),
    lon: float = Query(...),
    start: str = Query(...),
    end: str = Query(...)
):
    point = ee.Geometry.Point(lon, lat)
    coll = (
        ee.ImageCollection("COPERNICUS/S2_SR")
        .filterBounds(point)
        .filterDate(start, end)
        .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 20))
    )
    img = coll.first()

    if img is None:
        return {"error": "No image found for given parameters"}

    ndbi = img.normalizedDifference(["B11", "B8"]).rename("NDBI")
    mean = ndbi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point,
        scale=10
    ).getInfo()

    return {
        "mean_ndbi": mean.get("NDBI") if mean else None,
        "image_id": img.getInfo().get("id")
    }
