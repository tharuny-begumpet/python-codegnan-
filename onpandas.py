#series-single row
import pandas as pd
marks=pd.Series([50,50,30,54])
print(marks)

#data frame-multiple rows and multiple columns
import pandas as pd
details={'Name':["siri","usha","vani"],
                     'Age':[18,19,18],
                     'marks':[89,90,89]}
df=pd.DataFrame(details)
print(df)

# head used for getting no.of starting rows
print(df.head(1))

# tail used for getting no.of last rows
print(df.tail())

# shape is used for getting no.of rows and columns
print(df.shape)

# dtypes is for getting data type of each column
print(df.dtypes)

# info is used for getting information(rows,columns,datatypes,memory usage) about the dataframe
print(df.info())

# describe is also same like info , but if you want to get the info like
# infromation regarding the numbers - mean, max, min, std, count, percentages
print(df.describe())

# accessing specific columns
print(df['marks'])

'''loc selects rows/columns by label (names), 
while iloc selects by integer position starting from 0. For example, 
df.loc['name'] retrieves the row with label 'name', 
whereas df.iloc retrieves the first row regardless of its label.'''
print("iloc")
print(df.loc[2])

print(df.iloc[0:2])