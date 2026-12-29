import googlemaps as google

#Setting up the Google API key for the main code
API_KEY = "API_key"
gmaps = google.Client(API_KEY)



class googlemap:
    def __init__ (self, hotel, area):


        self.hotel = hotel
        self.area = area
        geocode =  gmaps.geocode(f"{hotel} {area}")      #searches for the location
        self.location = geocode[0]['geometry']['location'] if geocode else None         #Picks the top pick

    def res(self):

        if not self.location:        #if there is no location found with the respective hotel name, would return 
            return[]
        
        restaurants = gmaps.places_nearby(location=self.location, radius=10000, type="restaurant")      #gets the resturants around that specific location
        restaurant_result = restaurants.get("result", [])
        restaurant_destinations = [place["geometry"]["location"] for place in results]      #checks for each element in restaurant


        if not results:
            return[]
        restaurant_matrix = gmaps.distance_matrix(origins = [self.location], destinations = restaurant_destinations, mode = "driving")


    def hos(self):

        if not self.location:        #if there is no location found with the respective hotel name, would return 
            return[]
        
        hospitals = gmaps.places_nearby(location=self.location, radius=10000, type="hospitals")      #gets the hospitals around that specific location
        hospitals_result = hospitals.get("result", [])
        hospitals_destinations = [place["geometry"]["location"] for place in results]      #checks for each element in hospitals


        if not results:
            return[]
        hospitals_matrix = gmaps.distance_matrix(origins = [self.location], destinations = hospitals_destinations, mode = "driving")

        
        
potel = int('Enter the Hotel name')
ar = int('Enter City + State')


googlemap(potel,ar)