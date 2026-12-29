from gm import googlemap

hotel = input("Enter the Hotel name: ")
ar = input("Enter City + State: ")


hotel_review = googlemap(hotel, ar)
restaurants = hotel_search.res()
print(restaurants)
