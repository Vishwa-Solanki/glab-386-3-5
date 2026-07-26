# Exploratory Data Analysis on CSV data - Basic insights from the Data

## **Lab Overview**
        # This lab focuses on introducing fundamental data analysis techniques using Python's Pandas library. We'll primarily work with a CSV file containing employee data, exploring various methods to load, manipulate, and gain insights from it.

        # In this lab, we will demonstrate how to read a CSV file with or without a header, skip rows, skip columns, set columns to index, and many more with examples. And we will perform Exploratory Data Analysis EDA on a CSV file.

        # **Key Activities:**

        # 1. **Data Loading and Initial Exploration:**  We'll begin by importing the Pandas library and utilizing the `read_csv()` function to load the employee dataset into a Pandas DataFrame. We'll then use methods like `head()`, `tail()`, and `info()` to get an initial overview of the data's structure and content.
        # 2. **Data Handling Techniques:** We will delve into practical data handling strategies, such as skipping rows or selecting specific columns during the data loading process using parameters like `skiprows` and `usecols` with `read_csv()`.
        # 3. **Basic Exploratory Data Analysis (EDA):** We'll perform basic EDA to understand the dataset's characteristics. This includes examining data types, identifying potential missing values, and assessing the overall shape and size of the DataFrame.

        # **Learning Outcomes:**

        # By the end of this lab, you will be proficient in:

        # * Importing and utilizing the Pandas library in Google Colab.
        # * Loading CSV data into a Pandas DataFrame.
        # * Applying data manipulation techniques to extract desired information.
        # * Performing basic EDA to gain insights from datasets.


# **=================================**Example 1: Reading Data from CSVs**=================================

import pandas as pd

emp_df = pd.read_csv("./data/employee.csv")
print('-------------------------------Reading Data from CSVs----------------------------------')
print(emp_df)

# **=================================**Example 2: Viewing or Explore your Data**=================================
# The first thing to do when opening a new dataset is to print out a few rows to keep as a visual reference. We accomplish this with .head():

print('-------------------------------Reading Data from CSVs----------------------------------')

print(emp_df.head(6))
print(emp_df.head(10))
print(emp_df.tail(1))
print(emp_df.head(6))

# **=================================**Example 3: .info()**=================================
print('-------------------------------.info()----------------------------------')
print("Gives overall info")
emp_df.info()
# Note : df.info() prints summary details directly to the console and returns None.
# If you ran print(df.info()), the print() statement displays the function's returned value (None) at the very bottom. 
# To remove it, call df.info() directly without wrapping it in print().

# **.info()** provides the essential details about your dataset such as the number of rows and columns, the number of non-null values, what type of data is in each column, and how much memory your DataFrame is using.


# **=================================**Example 3: .shape**=================================
print('-------------------------------.shape----------------------------------')
print("Prints count of row and column and returns Tuple")
print(emp_df.shape)
# Note that .shape has no parentheses and is a simple tuple format (rows, columns). So, we have 15 rows and 4 columns in our employeeDataFrame.

# **=================================**Example 3: .shape**=================================

# df.columns is a Pandas attribute used to display the names of all columns in a DataFrame.
print('-------------------------------.columns----------------------------------')
print(emp_df.columns)

# **=================================**Example 5: Skip Rows**=================================

print('-------------------------------Skiprows----------------------------------')
print('------------------------------------------')
df = pd.read_csv("./data/employee.csv")
print(df)
print('------------------------------------------')
df = pd.read_csv("./data/employee.csv", header= None)
print(df)
print('------------------------------------------')
df = pd.read_csv("./data/employee.csv", header= None, skiprows = 5 )
print(df)
print('------------------------------------------')
df = pd.read_csv("./data/employee.csv", skiprows = 5 )
print(df)

# **========================**Example 6: Load Only Selected Columns**=============================
# 
# There are two common ways to use this argument:

# **Method 1:** Use usecols with Column Names

                # Syntax:
                # `df = pd.read_csv('my_data.csv', usecols=['column name one', 'column name two'])`

# **Method 2:** Use usecols with Column Positions

                # Syntax:
                # `df = pd.read_csv('my_data.csv', usecols=[0, 2])`

print('-------------------------------Load Only Selected Columns----------------------------------')
print('-------------------Whole df-----------------------')
df = pd.read_csv("./data/employee.csv")
print(df)
print("-------------------usecols= ['Name', 'Salary']-----------------------")
df = pd.read_csv("./data/employee.csv", usecols= ['Name', 'Salary'])
print(df)
print('---------------------usecols=[0,2]---------------------')
df = pd.read_csv("./data/employee.csv", usecols=[0,2])
print(df)