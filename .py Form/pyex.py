from pytexp2020 import data2020
from pytexp2019 import data2019
from pytexp1958 import data1958

#This is a combination of all of the datasets in one Python code. To examine the datasets, it may help to use RStudio with the R code.

import pandas as pd 
dataframe2020 = pd.DataFrame(data2020)
dataframe2019 = pd.DataFrame(data2019)
dataframe1958 = pd.DataFrame(data1958)

data = {
    "data2020" : data2020,
    "data2019" : data2019,
    "data1958" : data1958
}

NFL = pd.DataFrame(data)

