#TODAYS TOPIC:

# WRITING THE DATA IN EXCEL
#TO DO THAT WE NEED TO INSTALL AN APPLICATION openpyxl


#openpyxl :- to write the data in excel_file we use openpyxl

#workbook():- create a new excel workbook

#active:- gets the current sheet

from openpyxl import *

#create a new excel workbook
wb = Workbook()

#select first sheet in excel
sheet = wb.active   #in wb workbook i have to select 1st sheet

#write the data into excel
sheet['A1'] = 'name'      # a1,b1,c1,d1 are cell names
sheet['B1'] = 'place'      # 1 row got created headings
sheet['C1'] = 'email_id'
sheet['D1'] = 'phone_number'

#1 complete list specify 1 row

data_list = [
    ['ramya','bangalore','ramya@gmail.com','987654321'],
['sakshi','bangalore','sakshi@gmail.com','987654321'],
['hassen','bangalore','manova@gmail.com','987654321'],
['yashaswini','bangalore','yashwani@gmail.com','987654321']
]

for i in data_list:
    sheet.append(i)  # i am adding this above list into sheet

## to save excel file
wb.save("A14.xlsx")   #file name that what u gave


#-----------------------------------------------------------------------------------------------

#PYTEST:-

#pytest is the unit testing frame work
#testing the small portion of the code is called unit testing
#with the help of pytest we do unit testing


#in pytest for each page we create one class.
#for each web element we create one method.

#rules:
'''
filename should start with test_ or end with _test

example: test_filname.py or  filename_test.py'''

