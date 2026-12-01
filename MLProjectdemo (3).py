#!/usr/bin/env python
# coding: utf-8

# In[42]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive.zip")
df.head()


# In[47]:


print(df)


# In[48]:


print("dataset shape:",df.shape)


# In[49]:


df.head()


# In[50]:


df.info()


# In[51]:


df.describe()


# In[52]:


df.isnull().sum()


# In[53]:


sns.histplot(df["G3"])


# In[54]:


sns.boxplot(data=df,x='studytime',y='G3')


# In[55]:


sns.boxplot(data=df,x='sex',y='G3')


# In[57]:


sns.barplot(data=df,x='failures',y='G3')


# In[59]:


sns.scatterplot(data=df,x='absences',y='G3')


# In[60]:


sns.heatmap(df.corr(numeric_only=True))


# In[ ]:




