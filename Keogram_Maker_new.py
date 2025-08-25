#!/usr/bin/env python
# coding: utf-8

# In[1]:

import cv2
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# In[2]: Find dark frames average value

#input directory of calibration frames for specific imager
directory = "E:\\HER_250209\\ut08\\HER250209_08185477_16bit.tif"
imgs = []
ret, imgs=cv2.imreadmulti(filename= directory, mats=imgs, flags=cv2.IMREAD_UNCHANGED)


# Average calibration frames to a single image
imgMean = []

for image in imgs[0:100]:
    imgMean.append(image)

#print(len(imgMean))
newMean = np.array(imgMean)
#print(newMean.shape)
x = np.mean(newMean, axis=0)
plt.imshow(x)

## Average to a single number
xav1 = np.mean(x)
print(xav1)
#print(np.max(x))

##Flatten array and save to txt file
#x = x.flatten()
#newdirectory = directory[:-4] + ".txt"
#np.savetxt(newdirectory, x)

##Save to excel
#newdirectory = directory[:-4] + ".xlsx"
#df = pd.DataFrame(x).T
#df.to_excel(excel_writer = newdirectory)

##Save to npy format
#newdirectory = directory[:-4]
#np.save(newdirectory, x)

# In[3]: Read in tiff file(s)

#directory = "E:\\IMAGER_CAL_2025\\C14\\PYT_250512\\ut23\\PYT250512_23483386_16bit.tif"
imgs = []
#ret, imgs=cv2.imreadmulti(filename= directory, mats=imgs, flags=cv2.IMREAD_UNCHANGED)

ret, imgs=cv2.imreadmulti(filename="E:\\HER_250209\\ut08\\HER250209_08190196_16bit.tif", mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename="E:\\HER_250209\\ut08\\HER250209_08190196_16bit_X2.tif", mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename="E:\\HER_250209\\ut08\\HER250209_08190196_16bit_X3.tif", mats=imgs, flags=cv2.IMREAD_UNCHANGED)


# In[4]: Normalizing data to exposure time of 1s
    
#change this value based on the file
exposure = 0.019005
factor = 1/exposure
# normalimgs = []

#for image in imgs:
#    array = image*factor
#    normalimgs.append(array)

normalimgs = np.array(imgs)
normalimgs = normalimgs* factor
###Save to excel
#newdirectory = directory[:-4] + "new.xlsx"
#df = pd.DataFrame(normalimgs[0]).T
#df.to_excel(excel_writer = newdirectory)

# In[5]: Plot keogram

# Optimized keogram calculation: pre-allocate and use in-place operations

# This section extracts a horizontal slice from each normalized image and builds a keogram for visualization.
if len(normalimgs) > 0:
    
    # Get the shape of a single image (assumed all images are the same size)
    image_shape = normalimgs[0].shape
    num_images = len(normalimgs)
    num_columns = image_shape[1]
    
    # Pre-allocate a 2D array to hold the keogram slices (one row per image)
    keogram_slices = np.empty((num_images, num_columns), dtype=normalimgs[0].dtype)
    # Extract the horizontal slice at row 256 from each image
    for image_index, image_data in enumerate(normalimgs):
        keogram_slices[image_index, :] = image_data[256, :]
        
    # Transpose so that x-axis is time (image index), y-axis is pixel position, then subtract dark frame mean
    keogram_array = keogram_slices.T - xav1
    
    # Plot the keogram
    plt.imshow(keogram_array, aspect='auto', cmap='viridis', vmin=100, vmax=2000)
    plt.colorbar(mappable=None, cax=None, ax=None)
    plt.ylabel('Latitude (Deg) North')

# In[6]: Open a range of images

start = 2200
end = 4000
step = 100

imnum = start

for image in imgs[start:end:step]:
    plt.figure()
    plt.title(imnum)
    plt.imshow(image, aspect='auto', cmap='viridis', vmin=200, vmax=800)
    imnum = imnum + step
    
    #print(image.shape())

# In[7]: Open a single image

number = 80

plt.figure()
plt.title(number)
plt.imshow(calimgs[number], aspect='auto', cmap='viridis')

# In[8]: Finding light source averages, ratio of counts to Rayleighs

keo = []
for image in normalimgs:
    array = image
    slice1 = array[256,:]
    keo.append(slice1)
    

keo1 = np.array(keo).T-xav1
#red = keo1[100:300,3000:4085]
#green = keo1[100:300,3000:4085]
blue = keo1[100:300,3000:4085]

#add colorbar
plt.imshow(blue, aspect='auto', cmap='viridis', vmin=100, vmax=1500)

plt.colorbar(mappable=None, cax=None, ax=None)

#plt.xticks([0, 3125, 6250, 9375, 12500, 15625, 18750], [0, 10, 20, 30, 40, 50, 60])
#add colorbar here
#plt.xticks([0, 625, 1250, 1875, 2500, 3125, 3750], [0, 10, 20, 30, 40, 50, 60])
#plt.yticks([240, 224, 192, 128, 64, 32, 16], [64, 65, 66, 67, 68, 69, 70])
#plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter('\u00b0'))
#plt.xlabel('Minutes Passed Since 0:00 on January 3rd, 2011')
plt.ylabel('Latitude (Deg) North')

rg = 400
gg = 1800
bg = 290
bb = 800

# counts = np.mean(red)
# print(counts)
# ratio = rg/counts
# print(ratio)

# counts = np.mean(green)
# print(counts)
# ratio = gg/counts
# print(ratio)

counts = np.mean(blue)
print(counts)
ratio = bg/counts
print(ratio)


# In[9]:  Corrected keograms

directory = "E:\\HER_250209\\ut08\\HER250209_08185477_16bit.tif"
imgs = []
ret, imgs=cv2.imreadmulti(filename=directory, mats=imgs, flags=cv2.IMREAD_UNCHANGED)

#change this value based on the file
exposure = 0.100000
factor = 1/exposure
normalimgs = []

for image in imgs:
    array = image*factor
    normalimgs.append(array)

factor = 1.174041045080419

keo = []
for image in normalimgs:
    array = image
    slice1 = array[256,:]
    keo.append(slice1)
    

keo1 = np.array(keo).T-xav1
keo1 = keo1 * factor

#add colorbar
plt.imshow(keo1, aspect='auto', cmap='viridis', vmin=100, vmax=2000)
plt.colorbar(mappable=None, cax=None, ax=None)

#plt.xticks([0, 3125, 6250, 9375, 12500, 15625, 18750], [0, 10, 20, 30, 40, 50, 60])
#add colorbar here
#plt.xticks([0, 625, 1250, 1875, 2500, 3125, 3750], [0, 10, 20, 30, 40, 50, 60])
#plt.yticks([240, 224, 192, 128, 64, 32, 16], [64, 65, 66, 67, 68, 69, 70])
#plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter('\u00b0'))
#plt.xlabel('Minutes Passed Since 0:00 on January 3rd, 2011')
plt.ylabel('Latitude (Deg) North')


# In[10]: 
xav1 = 98



