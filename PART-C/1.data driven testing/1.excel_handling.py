'''
how to create excel file?

1.right click on (data driven testing)
2.click on  open in
3.click on explorer
4.go inside  data driven testing folder
5.right click on new select xlsx worksheet
6.give name to that sheet
7.write test data in excel file
8.save it (ctrl+s)


aftr saving open pycharm
inside data driven testing file create one pytho file (excel_handling)
inside this file we need to write code

#how to write code:
# 1.right click on xlsx file.click on copy path/referance,then click on absolute path
# 2.where ever the path single / is there give // slash
# 3.then write sheet name .in which sheet data is there
# 4.in which workbook u want to open the sheet.store that workbook  as a variable

'''

#--------------------------------------------------------------------------------------------------------
# steps to read data in excel:
# 1.open excel_tab
# 2.specify the sheet name
# 3.specify the row,colum

#------------------------------------------------------------------------------------------------------------------
#methods to remember:

#1.open_workbook(path) :- used for opening excel file

#2.sheet_by_name(sheetname):- used to open sheet

#3.row_values():- it has 3 arguments
'''
--->one arg :-
1.row_values(row_num) :- it will return list of specified row

--->two args:-
2.row_values(row_num,start_col):- return list of values from specified row,
                                  starting from the given column column upto the last column

------>three arguments:-

3.row_value(row_num,start_col,end_col+1):- it will return list of specified row,from specified start column to till specified end column
                                           same slicing process in python'''

'''
4.nrow :- it is a property.get the count total number of rows
5.ncols:- it is a property. get the count total number of cols
'''
#------------------------------------------------------------------------------------------------------------------------
#how to write code:
# 1.right click on xlsx file.click on copy path/referance,then click on absolute path
# 2.where ever the path single / is there give // slash
# 3.then write sheet name .in which sheet data is there
# 4.in which workbook u want to open the sheet.store that workbook  as a variable

#--------------------------------------------------------------------------------------------------------------


from xlrd import *
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(1)
print(row)'''


#to print 2nd row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(2)
print(row)'''

#to print 3rd row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(3)
print(row)'''

#to print 4th row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(4)
print(row)'''


#to print 5th row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(5)
print(row)'''

#to print 6th row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(6)
print(row)
'''

#to print 7th row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(7)
print(row)'''


#to print 8th row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(8)
print(row)
'''
#-------------------------------------------------------------------------------------------------------------------------------

# examples on using two arguments:

#print prajakthas place ,pincode and number
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(6,2)
print(row)
'''


#print yashwani pincode,phone
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(1,3)
print(row)
'''

#print shakshis password,place,phone
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(5,1)
print(row)'''

#phone number of manova
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(2,4)
print(row)'''
#---------------------------------------------------------------------------------------------------------------------------
#examples on using three arguments:

#place and pincode of shravani
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(4,2,4)  # row number,starting,ending+1
print(row)'''

#username,password of ramya
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row = sheet.row_values(3,0,2)
print(row)
'''
#------------------------------------------------------------------------------------------------------------------------

#to print nrows
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
row_count = sheet.nrows
print(row_count)
'''
#to print ncols
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
col_count = sheet.ncols
print(col_count)
'''
#-------------------------------------------------------------------------------------------------------------------------------

#to print all rows
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
for i in range(0,8):
    print(sheet.row_values(i))
'''
# starting 2 rows
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
for i in range(0,2):
    print(sheet.row_values(i))
'''
#starting 5 rows

'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet =wb.sheet_by_name("Sheet1")
for i in range(0,5):
    print(sheet.row_values(i))
'''

#print last 2 rows:
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
for i in range(6,8):
    print(sheet.row_values(i))'''

#print last 4 rows:

'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
for i in range(4,8):
    print(sheet.row_values(i))'''

#print all the rows leaving(except)  the 1st row
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
for i in range(1,8):
    print(sheet.row_values(i))'''
#--------------------------------------------------------------------------------------------------------------------------

#print all the users username,passwords

#yashwani username,password
#print(sheet.row_values(1,0,2)

#manova username,password
#print(sheet.row_values(2,0,2)

#ramya username,password
#print(sheet.row_values(3,0,2)

#shravani username,password
#print(sheet.row_values(4,0,2)

#sakshi username,password
#print(sheet.row_values(5,0,2)

#prajaktha username,password
#print(sheet.row_values(6,0,2)

#parvathi username,password
#print(sheet.row_values(7,0,2)

'''if we observe all the this only row number is changing remaing column numbers are same'''
#---------------------------------------------------------------------------------------------------------------------

#print all the users username,passwords ?
'''
wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
for i in range(1,sheet.nrows):            #insted of writing(1,8) in place of 8 we take nrows
    print(sheet.row_values(i,0,2))'''   # row value is only changing so we take i in place of row value (rowvalue,starting ,ending+1) slicing

#-----------------------------------------------------------------------------------------

#what ever the data i am reading in excel i want to write that data in facebook.

'''from selenium import webdriver
from time import sleep

wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
d = {}                          #empty didctionary . i want to store output in dictionary
for i in range(1,sheet.nrows):
    data=(sheet.row_values(i, 0, 2))   #[username,password] ; dictionary syntax: d[key]=value ;  d[data[0]] = data[1]
    d[data[0]] = data[1]   #data[0] is key , data[1] is value here key is username,value is password
print(d)

for i,j in d.items():         #i = username, j = password ; #looping the dictionary

    driver = webdriver.Chrome()  # launch browser
    driver.maximize_window()
    driver.get("https://www.facebook.com/")
    sleep(4)
    driver.find_element("name","email").send_keys(i)   #Enter username
    sleep(2)
    driver.find_element("name", "pass").send_keys(j)   #Enter password
    sleep(2)
    driver.find_element("xpath", "//div[@role = 'none']").click() #click login
    sleep(4)
    driver.close()'''

#data ne print chesthe manaki list format lo vasthadi o/p .dictionary lo list ne call chesthunnam.using indexing
#d[data[0]] = data[1]
#data[0] = username
#data[1] = password

#:d[data[0]] = data[1] this line give o/p like this:
#{'yashwini': 12345.0, 'manova': 56789.0, 'ramya': 12345.0, 'shravani': 78906.0, 'sakshi': 45602.0, 'prajaktha': 99876.0, 'parvathi': 23458.0}

# d.items() = It returns both key and value together as pairs
#dict_items([('yashwini', 12345.0),('manova', 56789.0),('ramya', 12345.0),('shravani', 78906.0),('sakshi', 45602.0),('prajaktha', 99876.0),('parvathi', 23458.0)])

#now we iterate this 1 tuple = 1 username,password as i,j
#inside tuple 2 values are there username,password

# if i take d in place of d.items then username and password it take it as 1 value
# so that we take d.items() it give like this ('yashwini', 12345.0) usename ,password now user = i ,pass = j we iterate


#----------------------------------------------------------------------------------------------------------------------

#example for instagram:
'''
from selenium import webdriver
from time import sleep

wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
d = {}
for i in range(1,sheet.nrows):
    data = (sheet.row_values(i,0,2))
    d[data[0]] = data[1]
print(d)

for i,j in d.items():   #iterate dictionary d.

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.instagram.com/?hl=en")
    sleep(3)
    driver.find_element("name","email").send_keys(i)
    sleep(3)
    driver.find_element("name", "pass").send_keys(i)
    sleep(3)
    driver.find_element("xpath", "//div[@role = 'none']").click()
    sleep(3)
    driver.close()
'''

#------------------------------------------------------------------------------------------------------------------------

#example on saucedemo.com web page
'''
from selenium import webdriver
from time import sleep

wb = open_workbook("C:\\Users\\pavan\\PycharmProjects\\Pythonselenium 2pm\\PART-C\\1.data driven testing\\excel_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")
d = { }                                     #empty dictionary
for i in range(1,sheet.nrows):  
    data = (sheet.row_values(i,0,2))
    d[data[0]] = data[1]   #syntax: d[key] = value
print(d)

for i,j in d.items():  #d.items return {[(username1 : pass),(username2 : pass)]}

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.saucedemo.com/")
    sleep(3)
    driver.find_element("id","user-name").send_keys(i)  # i=username
    sleep(3)
    driver.find_element("id","password").send_keys(j)   # j= password
    sleep(3)
    driver.find_element("class name","submit-button.btn_action").click() #login button click
    sleep(3)
    driver.close()

'''

#----------------------------------------------------------------------------------------------------------------------
#TODAYS TOPIC:

# WRITING THE DATA IN EXCEL
#TO DO THAT WE NEED TO INSTALL AN APPLICATION openpyxl


