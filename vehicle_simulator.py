import random

def generate_location():
    """
    Simulates vehicle GPS coordinates
    around Hyderabad location.
    """

    lat = 17.3850 + random.uniform(-0.01, 0.01)
    lon = 78.4867 + random.uniform(-0.01, 0.01)

    return lat, lon
if __name__ == "__main__":
    lat, lon = generate_location()
    print("Latitude:", lat)
    print("Longitude:", lon)