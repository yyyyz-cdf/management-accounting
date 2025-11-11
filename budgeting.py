import pandas as pd

pd.options.display.float_format='{:,.2f}'.format

def CVP(unit_price,unit_variable_costs,volumn,fixed_costs):
    sales=unit_price*volumn
    unit_marginal_contribution=unit_price-unit_variable_costs
    marginal_contribution=unit_marginal_contribution*volumn
    variable_costs=unit_variable_costs*volumn
    profit=(unit_price-unit_variable_costs)*volumn-fixed_costs
    return [unit_price,unit_variable_costs,unit_marginal_contribution,volumn,
    sales,variable_costs,marginal_contribution,fixed_costs,profit]

df=pd.DataFrame(CVP(1500,1000,30000,2000000),columns=['固定预算数'],
    index=['单价','单位变动成本','单位边际贡献','销售量','销售额','变动成本','边际贡献','固定成本','营业利润'])

df['实际数']=CVP(1600,1200,40000,2000000)
df['实际与固定预算差异']=df['实际数']-df['固定预算数']

df['弹性预算数']=CVP(1600,1000,40000,2000000)
df['实际与弹性预算差异']=df['实际数']-df['弹性预算数']
print(df)

Actual={'202401':CVP(1100,800,2000,150000.01),
'202402':CVP(1200,850,2100,180000.02),
'202403':CVP(1300,950,1900,210000.03)}

df=pd.DataFrame(Actual,index=['单价','单位变动成本','单位边际贡献','销售量','销售额','变动成本','边际贡献','固定成本','营业利润'])
print(df)

def rolling(df,act_month):
    n=act_month
    for i in range(12):
        f_unit_price=df.iloc[0,n-1]*1.005
        f_unit_variable=df.iloc[1,n-1]*1.004
        f_volumn=(df.iloc[3,n-1]+df.iloc[3,n-2]+df.iloc[3,n-3])/3
        f_fixed=(df.iloc[7,n-1]+df.iloc[7,n-2]+df.iloc[7,n-3])/3
        df['forecast'+str(i+1)]=CVP(f_unit_price,f_unit_variable,f_volumn,f_fixed)
        n+=1

rolling(df,3)
print(df)

df.insert(loc=3,column='201904',value=CVP(1350,970,2000,200000))
print(df)
