import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

plt.rcParams['font.family']='SimHei'
plt.rcParams['axes.unicode_minus']='False'
pd.options.display.float_format='{:,.2f}'.format

data=[[1,100,505],
    [2,130,608],
    [3,120,582],
    [4,245,1050],
    [5,190,780],
    [6,160,620],
    [7,133,542],
    [8,176,728],
    [9,150,679],
    [10,180,762],
    [11,215,978],
    [12,196,850]]

bg=pd.DataFrame(data,columns=['月份','产量','混合生产成本'])
print(bg)

def Gen(x1,y1,x2,y2):
    m=y2-y1
    n=x2-x1
    a=m/n
    b=y1-a*x1
    return ("\ty=%.2f*x+%.2f"%(a,b))

df=Gen(100,505,245,1050)
print(df)

xs=bg.corr()
print(xs)

x=bg['产量']
y=bg['混合生产成本']

poly=np.polyfit(x, y, deg=1)
print(poly)

z=np.polyval(poly,x)

plt.plot(x, y, 'o')
plt.plot(x, z)
plt.show()

bg['固定生产成本']=poly[1]
bg['变动生产成本']=bg['混合生产成本']-bg['固定生产成本']
print(bg)
