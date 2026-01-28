import ee

service_account = "gee-backend-sa@major-gee-project.iam.gserviceaccount.com"
key_path = r"C:\gee-keys\gee-key.json"

print("Initializing Earth Engine...")
credentials = ee.ServiceAccountCredentials(service_account, key_path)
ee.Initialize(credentials)
print("Earth Engine initialized successfully!")

# Test fetching a simple image
image = ee.ImageCollection("COPERNICUS/S2").first()
info = image.getInfo()
print("Image ID:", info["id"])
print("Number of bands:", len(info["bands"]))

