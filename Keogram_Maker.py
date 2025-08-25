#!/usr/bin/env python
# coding: utf-8

# In[1]:


import cv2
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# In[ ]:





# In[2]:


#Read in an hour of tiff images from 7 files
imgs = []
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X2.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X3.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X4.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X5.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X6.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)
ret, imgs=cv2.imreadmulti(filename='/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X7.tif', mats=imgs, flags=cv2.IMREAD_UNCHANGED)


# In[28]:


keo = []
for image in imgs:
    array = image
    slice1 = array[256,:]
    keo.append(slice1)

keo1 = np.array(keo).T
plt.imshow(keo1, aspect='auto', vmin=0, vmax=3000)
plt.xticks([0, 18750, 37500, 56250, 75000, 93750, 112500], [0, 10, 20, 30, 40, 50, 60])
plt.yticks([240, 224, 192, 128, 64, 32, 16], [64, 65, 66, 67, 68, 69, 70])
#plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter('\u00b0'))
plt.xlabel('Minutes Passed Since 0:00 on January 3rd, 2011')
plt.ylabel('Latitude (Deg) North')


# In[8]:


img = cv2.imread('/Volumes/AddieData24/SJF_110103/ut00/SJF110102_23595882_16bit_X2.tif', cv2.IMREAD_UNCHANGED)
plt.imshow(img)


# In[ ]:




