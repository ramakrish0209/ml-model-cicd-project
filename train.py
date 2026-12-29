#!/usr/bin/env python
# coding: utf-8

# In[1]:




# In[2]:


import pandas as pd


# In[3]:


df=pd.read_csv("Salary_dataset.csv")
df.head(3)


# In[4]:


df = df.drop(columns=["Unnamed: 0"])
df.head(3)


# In[5]:


x=df[['YearsExperience']]
y=df.Salary


# In[6]:


import matplotlib.pyplot as plt
plt.scatter(x,y, color='red', marker='.' )
plt.xlabel('YearsExperience')
plt.ylabel('Salary')
plt.title('Linear Regression')


# In[7]:


from sklearn.linear_model import LinearRegression


# In[8]:


model=LinearRegression()


# In[9]:


model


# In[10]:


print(type(model))


# In[11]:


model.fit(x,y)


# In[12]:


model.score(x,y)


# In[13]:


model.coef_


# In[14]:


model.intercept_


# In[15]:


model.intercept_+model.coef_*0


# In[16]:


prediction = model.predict([[0]])

print(prediction)


# In[17]:


import joblib
joblib.dump(model, "model.pkl")

print("Model saved as successfully as model.pkl")


# In[ ]:




