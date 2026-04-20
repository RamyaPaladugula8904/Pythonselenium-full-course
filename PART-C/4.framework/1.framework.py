#framework:-

#in frame we use all concepts
# here we are using hybrid frame work
#by using all the concept we test one application is called hybrid framework
#-----------------------------------------------------------------------



#hybrid frame work:-
#implementing pytest,pom,DDT and testing one application


#to creat 1 complete framework i have to follow project structure
#this below 4 are complasary

'''
folder/project structure

generic_utilities---------->excel files
object_repository--------->all the locatores
pom----------------------->creating class, create method,perform 
script----------------->test files
'''
from idna.idnadata import scripts

##################################################################################################



#step 1:-

#i create a new project (pythonselenium-framework-A14)
#inside it create 4 pytho packages
'''
generic_utilities
object_repository
POM
Script'''


#2nd step:-

#create file inside object_repository to store all the locators of registration page
# filed named as ---->register_locators
#register page lo unna locators anni ekkada rastham (name,email,password,register-button)


#3rd  step:-

#now for POM package
#create 1 file inside POM
#file name is --->register
#crete 1 seperate class for registration page
#put all the methods inside it


#################################################################################################################
'''                                      
frame worker:-

generic_utilities

object_repository--------------->folder

register_locators.py(keeps all the locators of register page)
login_page_loc.py(locators of login  page)
home_page_loc.py(locators of home page )
logout_page_loc.py(locators of logout page)


POM----------------------------->folder
register_page.py(ceating methods)
login_page.py(create methods)
home_page.py(create method)
logout_page.py(create methods)

Script
'''
##########################################################################################################

#4th step:-

'''
here we didn't write locators directly
so we need to import from register_locators file'''

#how to  import?
'''
 #where it locate.filename.import.class name  
'''
# from object_repository.register_locators import Register_Locators

#---------------------------------------------------------------------------------

#steps we did in POM file:-
'''
1.after importing locators from (register_locators file)
2.we create a class (Register_page)
3.inside the the class we write methods (test_function) for each web element
4.driver is common for each web element
5.so we  creata one constructor for driver.so that no need to call driver everytime.

'''

######################################################################################################################

# 5th step:-

#storing the data in excel

'''
Inside generic_utilities folder create an excel file

To create an excel file:

Right click on generic_utilities
Click on→Open in
Click on→Explorer
Go inside generic_utilities folder
Right click
Click on→ new
Click on →create microsoft excel worksheet and give name
Write test data in excel file
Save it(Ctrl+S)
'''

'''
Inside generic_utilties folder create one more file and name it as 
demoqspi.py

inside this folder we write code

right click on ?excel.xlsx for path (doller symbol unnadi click cheya kudadhu inkoti click cheyali)

'''

#-------------------------------------------------------------------------------------------------------------------------

#6th step:-
'''
create 2  files in scripts folder
                                                                                                                              
1.conftest.py
2.test_demoqspy
'''

#insde confetest file write fixture
#test_demoqspy is to run the script it is important file