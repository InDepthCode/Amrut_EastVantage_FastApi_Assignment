import math

def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees) using Haversine formula.
    
    Returns the distance in kilometers.
    """
    # Convert decimal degrees to radians 
    lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])
    
    # Haversine formula 
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a)) 
    
    # Radius of earth in kilometers. Use 3956 for miles
    r = 6371 
    return c * r

def get_bounding_box(lat: float, lon: float, distance_km: float):
    """
    Calculates the bounding box coordinates (min_lat, max_lat, min_lon, max_lon)
    for a given distance in kilometers from a center point.
    """
    # Earth's radius in kilometers
    r = 6371.0 
    
    # Angular distance in radians
    rad_dist = distance_km / r
    
    # Latitude bounds
    min_lat = lat - math.degrees(rad_dist)
    max_lat = lat + math.degrees(rad_dist)
    
    # Longitude bounds (adjust for latitude)
    # Cosine of latitude can be zero at the poles, avoid division by zero 
    if abs(math.cos(math.radians(lat))) > 1e-10:
        delta_lon = math.degrees(math.asin(math.sin(rad_dist) / math.cos(math.radians(lat))))
        min_lon = lon - delta_lon
        max_lon = lon + delta_lon
    else:
        # Near poles
        min_lon = -180.0
        max_lon = 180.0
        
    # clamp values
    min_lat = max(-90.0, min_lat)
    max_lat = min(90.0, max_lat)
    min_lon = max(-180.0, min_lon)
    max_lon = min(180.0, max_lon)
    
    return min_lat, max_lat, min_lon, max_lon
