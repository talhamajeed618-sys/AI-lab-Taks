import pandas as pd
import sklearn.linear_model 
from statistics import LinearRegression  


data = pd.read_excel("Student_Attendance_Dataset.xlsx")

print(len(data))

c = ['Lab 1','Lab 2','Lab 3','Lab 4','Lab 5','Lab 6','Lab 7','Lab 8','Lab 9','Lab 10']


data[c] = data[c].replace({"p":1,"A":0 })

x = data[c]

y = data['Final Marks']
# print(x,y)
model = LinearRegression()
model.fit(x,y)


n = [1,0,1,0,1,0,1,0,1,0]
print(n)

df = pd.DataFrame([n],columns=c)
md = model.predict(df)
print(md[0])

