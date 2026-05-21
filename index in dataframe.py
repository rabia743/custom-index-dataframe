import pandas as pd
dic = {"Employee":["ali","raza"],
       "Department":["CS","SE"]}
s = pd.DataFrame(dic, index=["Person 1", "Person 2"])
print(s)

# example 2
import pandas as pd
data = {"Name":["ali","raza"],
       "Subject":["CS","SE"]}
s = pd.DataFrame(data, index=["class 1", "class 2"])
print(s)