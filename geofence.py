from geopy.distance import geodesic

# Safe parking location
SAFE_LOCATION = (17.3850, 78.4867)

# Radius in meters
RADIUS = 500

def check_geofence(lat, lon):

    current_location = (lat, lon)

    distance = geodesic(
        SAFE_LOCATION,
        current_location
    ).meters

    if distance <= RADIUS:
        return True

    return False
if __name__ == "__main__":

    print(check_geofence(
        17.3851,
        78.4868
    ))

    print(check_geofence(
        17.5000,
        78.6000
    ))