# =======================
# Dictionary in Python:
# =======================
my_dict = {
    "key1": "value1",
    "key2": "value2",
    "key3": "value3",
    "key3": "value4"
} 

# Iteration over dictionary:
# Access the key:
for i in my_dict.keys():
    print(i)

# Access the value:
for j in my_dict.values():
    print(j)

# Access both:
for i, j in my_dict.items():
    print(i, j)


# ============================
# Change Items:
# ============================
# Update Dictionary:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.update({"year": 1996})
print(thisdict)


# ============================
# Nested Dictionaries:
# ============================
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}



# Access items in nested dictionaries:
print(myfamily["child2"]["name"])

# Loops through nested dictionaries:
for i in myfamily:
    print(i)
    for j in myfamily[i]:
        # print(j)
        pass


# GeoJSON file example
geojson_example = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [-122.4194, 37.7749]
            },
            "properties": {
                "name": "San Francisco",
                "population": 883305,
                "state": "California"
            }
        },
        {
            "type": "Feature",
            "geometry": {
                "type": "LineString",
                "coordinates": [
                    [-122.4194, 37.7749],
                    [-118.2437, 34.0522]
                ]
            },
            "properties": {
                "name": "SF to LA Route",
                "distance": 383
            }
        },
        {
            "type": "Feature",
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [-122.4, 37.8],
                    [-122.4, 37.7],
                    [-122.3, 37.7],
                    [-122.3, 37.8],
                    [-122.4, 37.8]
                ]]
            },
            "properties": {
                "name": "Sample Area",
                "area_type": "park"
            }
        }
    ]
}


# Access the coordinates of the first feature (San Francisco):
co_ordinates= []
for i in geojson_example["features"]:
    co_ordinates.append({
        "type": i["geometry"]["type"],
        "coordinates": i["geometry"]["coordinates"]
    })  
              
print(co_ordinates)


