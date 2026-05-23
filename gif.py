import imageio.v3 as iio

file_names = ["cat1.jpeg", "cat2.jpeg", "cat3.jpeg", "cat4.jpeg", "cat5.jpeg"]
images = []

for filename in file_names:
    images.append(iio.imread(filename))

iio.imwrite("cat.gif", images, duration = 100, loop = 0)