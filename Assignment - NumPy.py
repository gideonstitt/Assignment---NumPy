#!/usr/bin/env python
# coding: utf-8

# In[1]:


#1.
import numpy as np
print(np.__version__)


# In[4]:


#2.
array = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(array)
print(type(array))


# In[7]:


#3.
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data" #set the url location

data = np.genfromtxt(
    url, #assign the import data location
    delimiter=",",
    dtype=None, #allow for any data type
    encoding="utf-8" #read the text
)

print(data[:5]) #print first 5 rows


# In[8]:


#4.
petal_width = np.array([row[3] for row in data]) #extract the petal width column from 'data' imported above

indices = np.where(petal_width > 1.0)[0] #find the first occurrence of value > 1.0
first_index = indices[0] if indices.size > 0 else None

print("First index where petal width > 1.0:", first_index)
print("Value at that position:", petal_width[first_index])


# In[9]:


#5.
np.random.seed(100)
a = np.random.uniform(1, 50, 20)

a = np.clip(a, 10, 30) #limit values to between 10 and 30, replacing those below/above with the min/max
print(a)

