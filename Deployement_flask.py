import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle
data ={
    "year": [2000,2001,2002,2003,2004],
    "price":[1000,2000,3000,4000,5000]
}
df =pd.DataFrame(data)
X =df[["year"]]
Y =df[["price"]]

model = LinearRegression()
model.fit(X,Y)
with open("linear_model.pkl","wb") as obj:
   pickle.dump(model,obj)