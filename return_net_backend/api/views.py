from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ReturnProduct
from math import radians, cos, sin, asin, sqrt

# Haversine Formula to calculate distance between two GPS points
def haversine(lon1, lat1, lon2, lat2):
    lon1, lat1, lon2, lat2 = map(radians, [float(lon1), float(lat1), float(lon2), float(lat2)])
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a)) 
    r = 6371 # Radius of earth in kilometers
    return c * r

class FindMatchView(APIView):
    def post(self, request):
        curr_lat = request.data.get('latitude')
        curr_lon = request.data.get('longitude')

        if curr_lat is None or curr_lon is None:
            return Response({"error": "Location required"}, status=status.HTTP_400_BAD_REQUEST)

        all_products = ReturnProduct.objects.filter(status='PENDING')
        matches = []

        for product in all_products:
            distance = haversine(curr_lon, curr_lat, product.longitude, product.latitude)
            
            # Impact Calculation: 0.2kg of CO2 saved per km redirected
            co2_saved = round(distance * 0.2, 2)

            # Logic: Show all for demo, but calculate real metrics
            if True: 
                matches.append({
                    "id": product.id,
                    "product": product.product_name,
                    "distance": round(distance, 2),
                    "co2_saved": co2_saved,
                    "status": product.status,
                    "order_id": product.order_id
                })

        return Response({"matches": matches})