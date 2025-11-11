import pandas as pd
import datetime as dt
from sympy import *

result=0
for i in range(10):
    result+=100*(1+6.5/100)**i
print(result)

invest=([100,'2020-5-1'],
    [150,'2021-1-1'],
    [180,'2021-8-1'])
rate_year=0.12
target_time='2022-12-31'
df=pd.DataFrame(invest,columns=['投资额','投资时间'])
df['投资时间']=pd.to_datetime(df['投资时间'])
target=dt.datetime.strptime(target_time,'%Y-%m-%d')
df['时间间隔']=(target-df['投资时间']).dt.days
print(df)

rate=(1+rate_year)**(1/365)-1
df['系数']=(1+rate)**df['时间间隔']
df['时间价值']=df['投资额']*df['系数']
print(df)

def TVM(rate_year,target_time,*invest):
    rate=(1+rate_year)**(1/365)-1
    target=dt.datetime.strptime(target_time,'%Y-%m-%d')
    df=pd.DataFrame(invest,columns=['投资额','投资时间'])
    df['投资时间']=pd.to_datetime(df['投资时间'])
    df['间隔时间']=(target-df['投资时间']).dt.days
    df['系数']=(1+rate)**df['间隔时间']
    df['时间价值']=df['投资额']*df['系数']
    return df,df['时间价值'].sum()

df1,result1=TVM(0.12,'2022-12-31',[100,'2020-5-1'],[150,'2021-1-1'],[180,'2021-8-1'])
print(df1)
print(result1)

data={'投资成本':[1000000,1000000,0,0,0,0,0],
'销售收入':[0,0,2000000,2000000,2000000,2000000,2000000],
'付现成本':[0,0,1200000,1230000,1260000,1290000,1320000],
'折旧':[0,0,400000,400000,400000,400000,400000]}

df=pd.DataFrame(data)
print(df)

df['营业利润']=df['销售收入']-df['付现成本']-df['折旧']
df['所得税']=df['营业利润']*0.25
df['税后营业利润']=df['营业利润']-df['所得税']
df['现金净流量']=df['税后营业利润']+df['折旧']-df['投资成本']
df['折现系数']=(1+0.1)**df.index
df['现金流折现']=df['现金净流量']/df['折现系数']
print(df)

NPV=df['现金流折现'].sum()
print(NPV)

df['现金净流量累计']=df['现金净流量'].cumsum()
df['现金流折现累计']=df['现金流折现'].cumsum()
print(df)

y=0
for i, cf in df['现金净流量'].items():
    x=Symbol("x")
    y=cf/(1+x)**i+y
print(y)

def newton(y,x0=0.001,e=1e-6):
    x_n=x0-(y.subs(x,x0)/diff(y).subs(x,x0))
    while abs(x_n-x0)>e:
        x0=x_n
        x_n=x0-(y.subs(x,x0)/diff(y).subs(x,x0))
    return x_n

result=newton(y)
print(result)
