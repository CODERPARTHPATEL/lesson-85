import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

####Import dataset####

data = pd.read_csv('Weather Dataset.csv')

data.head(5)
data.info()

data.isnull().sum()

mean_temp = np.mean(data['Temperature (C)'])
print('when temp is',mean_temp)

var_temp = np.var(data['Temperature (C)'])
print('variation of temp is',var_temp)

SD_temp = np.std(data['Temperature (C)'])
print('standard divistion of temp is',SD_temp)


for i in range (1,13):
    month = data.loc[data['month']==i]['Temperature (C)']
    print('for month'+str(i))
    print('for month'+str(np.mean(month)))
    print('for month'+str(np.std(month))+'\n')