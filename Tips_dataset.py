#!/usr/bin/env python
# coding: utf-8

# In[1]:


pip install --upgrade seaborn


# In[2]:


import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


# In[3]:


import seaborn as sns
import matplotlib.pyplot as plt

#Load sample data
tips = sns.load_dataset("tips")

#Set a visual theme
sns.set_theme(style = "darkgrid")


# In[4]:


sns.get_dataset_names()


# In[5]:


tips


# In[6]:


#Save to CSV
tips.to_csv("tips_dataset.csv", index = False)


# In[7]:


import os
os.getcwd()


# In[9]:


plt.figure(figsize = (8,6))


# In[10]:


#1. Scatter Plot: Total Bill vs Tip, with Hue and Size

sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", size="size", palette="deep")
plt.title("Scatter Plot: Total Bill vs Tip by Time and Size")
plt.show()


# In[12]:


# Line Plot : Total Bill by Party Size, Split by sex

sns.lineplot(data=tips, x="size", y="total_bill", hue="sex", ci=None, marker="o")
plt.title("Line Plot: Total Bill by Party Size and Sex")
plt.show()


# In[13]:


# 3. Bar Plot: Average Total Bill by Day, split by Sex

sns.barplot(data=tips, x="day", y="total_bill", hue="sex", palette="muted")
plt.title("Bar Plot: Average Total Bill by Day and Sex")
plt.show()


# In[14]:


# 4. Box Plot: Total Bill by Day, split by Time

sns.boxplot(data=tips, x="day", y="tip", hue="smoker", palette="Set2")
plt.title("Box Plot: Tips by Day and Smoker Status")
plt.show()


# In[15]:


## 5. Violin Plot: Total Bill by Day, split by Time

sns.violinplot(data=tips, x="day", y="total_bill", hue="time", split=True, palette="pastel")
plt.title("Violin Plot: Total Bill by Day and Time")
plt.show()


# In[16]:


# 6. Count Plot: Orders by Day, split by Smoker

sns.countplot(data=tips, x="day", hue="smoker", palette="dark")
plt.title("Count Plot: Orders by Day and Smoker Status")
plt.show()


# In[17]:


# 7. Regression Plot: Total Bill vs Tip with regression line

sns.regplot(data=tips, x="total_bill", y="tip", scatter_kws={"s": 50}, line_kws={"color": "red"})
plt.title("Regression Plot: Total Bill vs Tip")
plt.show()


# In[18]:


#8. Histogram (Distribution Plot): Total Bill with KDE

sns.histplot(data=tips, x="total_bill", kde=True, bins=20, color="blue")
plt.title("Histogram: Distribution of Total Bill")
plt.show()


# In[19]:


#9. Pair Plot: Relationships between numerical variables

sns.pairplot(tips, hue="sex", vars=["total_bill", "tip", "size"], palette="husl")
plt.suptitle("Pair Plot: Numerical Variables by Sex", y=1.02)
plt.show()


# In[20]:


# 10. Catplot (Point Plot): Tip by Day and Sex

sns.catplot(data=tips, x="day", y="tip", hue="sex", kind="point", palette="bright")
plt.title("Catplot (Point): Tips by Day and Sex")
plt.show()


# In[21]:


# 11. Joint Plot: Total Bill vs Tip with marginal distributions
sns.jointplot(data=tips, x="total_bill", y="tip", kind="scatter", hue="smoker", palette="coolwarm")
plt.suptitle("Joint Plot: Total Bill vs Tip by Smoker", y=1.02)
plt.show()


# In[22]:


# 12. FacetGrid: Total Bill by Day, faceted by Time and Smoker
g = sns.FacetGrid(tips, col="time", row="smoker", margin_titles=True)
g.map(sns.histplot, "total_bill", bins=15)
g.fig.suptitle("FacetGrid: Total Bill by Time and Smoker", y=1.02)
plt.show()


# In[23]:


# 13. Strip Plot: Tips by Day, colored by Sex
plt.figure(figsize=(8, 6))
sns.stripplot(data=tips, x="day", y="tip", hue="sex", palette="Set1", jitter=True)
plt.title("Strip Plot: Tips by Day and Sex")
plt.show()


# In[24]:


# 14. KDE Plot: Total Bill density by Sex
plt.figure(figsize=(8, 6))
sns.kdeplot(data=tips, x="total_bill", hue="sex", fill=True, palette="tab10")
plt.title("KDE Plot: Total Bill Density by Sex")
plt.show()


# In[ ]:




