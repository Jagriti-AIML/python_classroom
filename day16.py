# from geopy.geocoders import Nominatim

# geolocator = Nominatim(user_agent="geoapi")

# location = geolocator.reverse("12.97,77.59")

# print(location.address)

# packing & unpacking
# point=10,20
# print(point)
# x,y=point
# print(x,y)

#extended unpacking with*
# first,*rest=(1,2,3,4)
# print(first)
# print(rest) 

# dot product in code
# a=(2,3)
# b=(4,5)
# dot_product=a[0]*b[0]+a[1]*b[1]
# print("dot product:",dot_product)

#enumerate-: index & value
colors=("red","green","blue")
for i ,c in enumerate (colors):
    print(i,c) 
