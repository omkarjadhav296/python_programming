red = [[0.1, 0.2, 0.1], [0.2, 0.5, 0.2], [0.5, 0.2, 0.1]]

# for i in range(len(band_red)):
#     for j in range(len(band_red[i])):
#         if band_red[i][j] < 0.2:
#             print(f"water detected at position ({i}, {j})")
#         else:
#             print(f"no water detected at position ({i}, {j})")

# water_count = 0
# for i in range(len(band_red)):
#     for j in range(len(band_red[i])):
#         if band_red[i][j] < 0.2:
#             water_count += 1
#             print(f"water count: {water_count}")
#         else:
#             print(f"no water detected at position ({i}, {j})")

# def water_count(band_red):
#     water_count = 0
#     for i in range(len(band_red)):
#         for j in range(len(band_red[i])):
#             if band_red[i][j] < 0.2:
#                 water_count += 1
#                 print(f"water count: {water_count}")
#             else:
#                 print(f"no water detected at position ({i}, {j})")
#     return water_count

# water_count(red)



# # Reading .tiff files
# import rasterio
# import os

# file_path = r"./ImageData/44Q_20170101-20180101.tif"
# all_files = os.listdir(file_path)

# Loop through all files in the directory
# for i in range(len(all_files)):
#     file = all_files[i]
#     if file.endswith(".tiff") or file.endswith(".tif"):
#         print(f"Reading TIFF file at location: {file}")

#         # construct full file path
#         Full_path = os.path.join(file_path, file)
#         print(Full_path)

#         # Open the tiff file using rasterio:
#         with rasterio.open(Full_path) as dataset:
#             # read the data from the tiff file
#             data = dataset.read(1)  # read all bands

# with rasterio.open(file_path) as dataset:
#     data = dataset.read(1)  # read the first band of the dataset
#     # print(data)
#     print(dataset.shape)  # print the shape of the data array
#     # print(data.count)  # print the number of bands in the dataset
#     print(dataset.height)  # print the height of the data array
#     print(dataset.width)  # print the width of the data array
#     print(dataset.crs)  # print the coordinate reference system of the dataset

# import matplotlib.pyplot as plt

# plt.imshow(data, cmap='gray')
# plt.title('Band 1')
# plt.show()

# # ELSE statement example:
# numbers = [1, 2, 3, 4, 5, 9]

# for i in range(len(numbers)):
#     print(f"Index: {i}, Value: {numbers[i]}")
    
#     if numbers[i] % 2 == 0:
#         print(f"Found a multiple of 2: {numbers[i]}")
#         continue
# else:
#     print("No multiples of 2 found")

# # The Match statement example:
# light_color = "blue"

# match light_color:
#     case "red":
#         print("Stop")
#     case "yellow":
#         print("Caution")
#     case "green":
#         print("Go")
#     case _:
#         print("CAUTION: Unrecognized light color")

# # defining the function
# def get_square(number, power=2):
#     return number ** power

# print(get_square(power= 4, number=4))



# # The Lambda Expression:
# # Custom sorter problem based on the second element of a list of tuples
# points = [(1, 9), (4, 1), (5, 5), (2, 8)]

# points.sort( 
#     key= lambda point: point[1]
# )
# print(points)



def square(x):
    """
    Docstring for estimating the square of number
    
    Args:
    x: x is the number to be squared
    """
    return x ** 2

print(square.__doc__)