import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
import itertools
from collections import deque

plt.rcParams['font.family']='SimHei'
plt.rcParams['axes.unicode_minus']=False
pd.options.display.float_format='{:,.2f}'.format

def moving(origin, step):
    it=iter(origin)
    data=deque(itertools.islice(it, step-1))
    s=sum(data)
    data.appendleft(0)
    for elem in it:
        s+=elem-data.popleft()
        data.append(elem)
        yield round(s/step,2)

if __name__ == '__main__':
    step_value=3
    origin_data=[260,229,251,239,263,255,247,259,242,253,249,254]
    forecast=list(moving(origin_data, step_value))
    print("预测值：", forecast)

forecast=origin_data[:step_value]+forecast
origin_data=origin_data+origin_data[-1:]

def plt_show(origin_data, forecast_data):
    x_axis_data=[1,2,3,4,5,6,7,8,9,10,11,12,"2023.01"]
    plt.plot(x_axis_data, forecast_data, 'bo-', label='预测值')
    plt.plot(x_axis_data, origin_data, 'r*', label='实际值')
    plt.legend()
    plt.grid()
    plt.xlabel("月份")
    plt.ylabel("销售量")
    plt.show()

plt_show(origin_data, forecast)

def exponential_smoothing(actual_data, coeff_a, first_forecast=None):
    forecast_data=[]
    if not first_forecast:
        forecast_data.append(actual_data[0])
    else:
        forecast_data.append(first_forecast)
    for data in actual_data:
        forecast_value=coeff_a*data+(1-coeff_a)*forecast_data[-1]
        forecast_data.append(round(forecast_value, 2))
    return forecast_data

if __name__ == '__main__':
    a=0.3
    first_value=257
    origin_value=[260,229,251,239,263,255,247,259,242,253,249,254]
    smooth_value=exponential_smoothing(origin_value,a,first_value)
    print("预测值:",smooth_value)

origin_x_data=['1','2','3','4','5','6','7','8','9','10','11','12']
forecast_x_data=['1','2','3','4','5','6','7','8','9','10','11','12','2023.01']

def plot_show2(origin_axis,origin_data,forecast_axis,forecast_data):
    with plt.style.context('seaborn-white'):
        plt.rcParams['font.sans-serif']=['SimHei']
        plt.plot(origin_axis,origin_data,'r*',label='实际值')
        plt.plot(forecast_axis,forecast_data,'bo-',label='预测值')
        plt.legend(loc="best")
        plt.grid(True)
        plt.xlabel("月份")
        plt.ylabel("销售量")
        plt.show()

plot_show2(origin_x_data,origin_value,forecast_x_data,smooth_value)

data2=[[1,501],
[2,513],
[3,540],
[4,546],
[5,577],
[6,588],
[7,614],
[8,630],
[9,639]]

mg=pd.DataFrame(data2,columns=['月份','销售量'])
print(mg)

xs=mg.corr()
print(xs)

x=mg['月份']
y=mg['销售量']

poly=np.polyfit(x,y,deg=1)
print(poly)

z=np.polyval(poly,x)

plt.plot(x,y,'o')
plt.plot(x,z)
plt.show()

z10=np.polyval(poly,10)
z11=np.polyval(poly,11)
z12=np.polyval(poly,12)
print(z10,z11,z12)
