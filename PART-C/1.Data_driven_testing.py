#Data-Driven Testing (DDT) means:
#👉 You run the same test multiple times with different data.
#in 1.data driven testing. test data and test script will be seperated


#🔁 How it works (Step-by-step):

'''
Read data from file (Excel/CSV)
Take one row of data
Run test (example: login)
Repeat for next row'''

#example:
'''
* testing facebook usename test field
* whatever data we pass inside the text field we called it as test data
alphabets  = arbin
number = 12345

# arbin,12345 are test data

1.we will store all test data in one file
2.we write script only once in one file

#execution:
#script read values one by one when we click run 
#inseted of writing multiple scripts
'''

'''
selenium cannot read xl data
xlrd 3rd party tool is used to read xl data 
'''
'''
🧠 Simple Idea

Instead of writing many test cases like:

Login with user1/password1
Login with user2/password2
Login with user3/password3

❌ Writing separate code for each = bad practice'''


# from selenium import webdriver
# from time import sleep
# driver = webdriver.Chrome()
# driver.maximize_window()
