import pandas as pd 
data ={'name':['jack','masa','tanya','Jim','Annie' ], 'tenure':[42,52,36,24,73], 'employees':[4,24,31,2,3], 'inventory':[25,94,57,62,70]} 
df=pd.DataFrame(data,columns= ['name','tenure','employees','inventory'])
print(df)
df.corr() 
df.corr(method='pearson') 
df.corr(method='kendall')
df.corr(method='spearman')