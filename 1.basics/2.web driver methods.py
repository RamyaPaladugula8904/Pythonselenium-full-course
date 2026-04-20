
'''from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)
driver.maximize_window()'''


#NAVIGATION METHODS

#1.get()
''' get():open the application in web page'''

#example:
'''driver.get("https://www.facebook.com/")
driver.get("https://www.instagram.com/accounts/login/?hl=en")'''
#------------------------------------------------------------------------------------------------

#2.back()
'''back(): it will tack to previous page'''

#example:

'''driver.get("https://www.facebook.com/")
sleep(3)                                   # after 3 seonds insta will open
driver.get("https://www.instagram.com/accounts/login/?hl=en")
sleep(3)
driver.back()'''
#------------------------------------------------------------------------------------------------

#3.forward():
'''forward(): it take one step forward in web page'''

#example:

'''driver.get("https://www.facebook.com/")
driver.get("https://www.instagram.com/accounts/login/?hl=en")
driver.back()
driver.forward()'''

'''in the above example 1st FB open and then INSTA will open.
next it go back to facebook and then again it forward to instagram'''

#other examples:

'''driver.get("https://www.facebook.com/")
driver.forward()    # in this example once i open the facebook i gave forward.
# to move forward i didnt gave another page.so there is no action.stay in same page.no error.'''
#------------------------------------------------------------------------------------------------

#4.refresh():

'''refresh : this will work equivalent to refreh button'''
'''used to reload the same page'''
'''returns none'''

#syntax : driver.refreh()

#example:

'''driver.get("https://www.facebook.com/")
sleep(9)
driver.refresh()
sleep(3)'''

#example:
'''driver.get("https://www.facebook.com/")
driver.get("https://www.instagram.com/accounts/login/?hl=en")
sleep(3)
driver.refresh()
sleep(3)'''
#------------------------------------------------------------------------------------------------

#5.maximize_window():

'''it is used for maximizing the browser window'''
'''this will work same as maximize button'''
'''no arguments'''
'''return none'''

#syntax: driver.maximize_window()

#example()

'''driver.get("https://www.facebook.com/")
driver.maximize_window()'''
#------------------------------------------------------------------------------------------------

#6.minimize_window():

'''it is used for minimizeing the browser window'''
'''this will work same as minimize button(-)'''
'''no arguments'''
'''return none'''

#syntax: driver.minimize_window()

#example()

'''driver.get("https://www.facebook.com/")
sleep(4)   #wait for 4 seconds and then screen get minimize
driver.minimize_window()'''
#------------------------------------------------------------------------------------------------

#7.FULLSCREEN() method:

'''it is used to put browser window on full screen mode'''
'''it will work same as F11 key'''
'''it return none'''
'''no arguments'''
'''only view port are is visible '''

#syntax: driver.fullscreen_window()

'''driver.get("https://www.facebook.com/")
sleep(4)
driver.fullscreen_window()'''
#----------------------------------------------------------------------------------------------------------

#8.set_window_size() :

'''it is used to set the size of the window by providing height and width'''
'''this method accepts 2 arguments (height ,width)
1st argument is width and 2nd argument is height
returns none
'''

'''syntax : driver.set_window_size(width,height)'''

#example:

'''driver.get("https://www.facebook.com/")
a=100
b=200
driver.set_window_size(a,b)
sleep(4)'''

#example:2 : entering false in place of width .it take false as 0
'''driver.get("https://www.facebook.com/")
driver.set_window_size(False,1000)
sleep(4)'''

#example-3 : here it take true as 1
'''driver.get("https://www.facebook.com/")
driver.set_window_size(True*5000,1000)'''

#example-4 : passing a negative values

'''driver.get("https://www.facebook.com/")
driver.set_window_size(-1000,-1000)'''
#----------------------------------------------------------------------------------------

#9.set_window_position():

'''1.it is used to movie my browser window to a specifie position
2.this method accept 2 arguments 
3. i.e : x & y 
4. x: distance from left edge of the screen
5. y: distance from top edge of the screen.'''

#example-1:

'''driver.get("https://www.facebook.com/")
driver.set_window_position(100,0)'''

#example-2:
'''driver.get("https://www.facebook.com/")
driver.set_window_position(0,300)'''

#example-3:
'''driver.get("https://www.facebook.com/")
driver.set_window_position(100,100)'''

#example-4

'''driver.get("https://www.facebook.com/")
driver.set_window_position(-100,-100)'''
#---------------------------------------------------------------------

#10.get_window_size():

'''1.it is used to return weidth and height of the windows
2.return size of the window in dictonary format
3.accepts no arguments'''

#syntax : driver.get_window_size()

#example-1
'''driver.get("https://www.facebook.com/")
print(driver.get_window_size())'''

#example-2 : iwant only height from dictionary

'''
driver.get("https://www.facebook.com/")
a = (driver.get_window_size())
print(a['height'])'''

#dict[key] give value

#example-3: i want only width

''''driver.get("https://www.facebook.com/")
a = (driver.get_window_size())
print(a['width'])'''
#----------------------------------------------------------------------

#11.get_window_position():
'''in which position my chrome browser is opening we see here so we didnt pass x,y values'''

#exampe-1
'''driver.get("https://www.facebook.com/")
a= (driver.get_window_position())
print(a)'''


#exampe-2 : i want x axis value

'''driver.get("https://www.facebook.com/")
a= (driver.get_window_position())
print(a['x'])'''



#exampe-3: i want y axis value

'''driver.get("https://www.facebook.com/")
a= (driver.get_window_position())
print(a['y'])'''

#----------------------------------------------------------------------------------------

#METHODS MEANS THERE IS A PARENTHASIS()
# METHOD IS USED TO PERFORM AN ACTION
#METHOD SOME TIME RETURN VALUES SOME TIME MAY NOT RETURN VALUES

#PROPERTIES:
#--------------------

#PROPERTIES ARE USED TO FETCH/RETURN THE DATA
#IT WILL NOT PERFORM ANY ACTION
#FOR PROPERTIES THERE IS NO PARANTHASIS()
#IN SIDE PROPERTIES WE HAVE MANY PROPERTIES

#VALIDATION PROPERTIES IS ONE OF THE PROPERTY IN PROPERTIES


#VALIDATION PROPERTIES:

'''1.we are get to know whether we are navigating to correct page'''

#------------------------------------
# we have 3 validation properties

'''1.driver
2.current_url
3.page_source'''

#------------------------

#12.current_url:

#1.it is used to fetch current url of the page

#example:
'''driver.get("https://www.facebook.com/")
a=(driver.current_url)
print(a)
print(type(a))'''
#-------------------------------------------------------

#13.title:

'''1.to fetch the title of the page we used it
2.it returns title of the page
3.return type will be string'''

#syntax : driver.title

#example-1:

'''driver.get("https://www.facebook.com/")
sleep(3)
a=driver.title
print(a)'''

#example-2 : if i keep screen as fullscreen will i get title?
'''driver.get("https://www.facebook.com/")
sleep(3)
driver.fullscreen_window()
sleep(3)
print(driver.title)'''

#example-3: if i maximize the screen will i get the title name as output?

'''driver.get("https://www.amazon.com/")
sleep(3)
driver.minimize_window()
sleep(4)
print(driver.title)'''

#example-4: directly print title

'''print(driver.title)----------------->no title will come'''


#-------------------------------------------------------------------------------

#14.page_source:

'''1.it is a property
2.it is used to fetch source code of the page
3.return source code'''

'''syntax: driver.page_source'''

#example-1:
'''driver.get("https://www.amazon.com/")
print(driver.page_source)'''


#---------------------------------------------------------------------------------------


#15. window_handles:

# this property is used to capture the tab ID's
# it will return tab id's in the form of list of strings
# example: ['id1','id2','id3']
#len of list = number of tabs opened
# 3=3

#USAGES:

## we use this window_handle to detect how many tabs are opened
#UNIQUELY IDENTIFY EACH TAB

'''lets take example:

1. i take chrome browser in that i open multiple tabs
2.selenium not get to no on which tab i have to perform testing
3.i have to specifie the tab to the selenium  
4. for each and every tab there is an unique id
5.now i want to perform action on facebook.now  i will specifie to the selenium to go and perform  action on tab ( facebook id)'''

#example-1:

'''driver.get("https://www.amazon.com/")
print(driver.window_handles)'''

'''driver.get("https://www.amazon.com/")
driver.get("https://facebook.com/")
print(driver.window_handles)'''

# in above example all 2 web pages are open in 1 tab and give 1 id

#in window_handle : manam manual ga tabs open chesina aa tabs aanni consider chesi.enni tabs open unte anni id's isthadi

#-----------------------------------------------------------------------------

# 16.current_window_handle:

# fetch the tab id where my control is present
#by default control will present in 1st tab

#syntax: driver.current_window_handle

''''1.it is also a property
2.this will also prient id
3.it will return only one tab id
4.how many tabs i opend it doesnt matter
5.where evrer my controll present that tab id only it give.'''

#example:
'''driver.get("https://www.amazon.com/")
driver.get("https://facebook.com/")
print(driver.window_handles)'''

#a tab lo acton jaruguthe aa tab id a isthadi

#example:
'''driver.get("https://www.amazon.com/")
sleep(3)
driver.get("https://facebook.com/")
sleep(3)
driver.get("https://flipkart.com/")
sleep(3)
print(driver.current_window_handle)'''

#example_3:

'''driver.get("https://www.amazon.com/")
sleep(5)
driver.get("https://facebook.com/")
sleep(3)        #---------------------manually open 2 more windows now check output
print(driver.window_handles)
print(driver.current_window_handle)'''

# in the above example first 2 webpages opened in 1 tab. i manually open 2 more tabs
#now i get 3 id's  as output
# after i get current_window_handle : 1 id as output
# if we compare window_handle 1st id and current window_handle id both the id's are same

#example:


#-------------------------------------------------------------------------------------------------------------------------

#17. switch_to.window():

'''1.it is used to switch driver control from 1 tab to another
2.if we didnt switch the controll means.controll always be in 1st tab
 .so i can perform action only in 1st tab
4.to perform action in other tabs i have to switch my controll to that specific tab
5.it accept one argument i.e: id
6.return none'''

#syntax:  driver.switch_to.window()

#examples-1:

'''driver.get("https://www.amazon.com/")
sleep(4)                              #--------manually i open 1 new tab
a=driver.window_handles               # it retun 2 id's amazon and new tab id as list format ['id1','id2']
driver.switch_to.window(a[1])         # by using indexing i pass a[1]. so i get new tab id in place a[1]
print(driver.window_handles)           # it give id's of 2 tabs
print(driver.current_window_handle)    # it give current window id'''

# o/p: now it switch from amazon tab to new tab

# 1Q.in which tab amazon will open ?

'''driver.get("https://www.instagram.com/")   # insta opened in 1st tab
sleep(4)                           #manually open one new tab
a=driver.window_handles            # it give 2 tab ids
driver.switch_to.window(a[1])      # here it switch to 2nd tab
driver.get("https://www.amazon.com/") # amazon opened in 2nd tab'''

#execution:
# in this example 1st insta will open in 1st tab
#next step manally i open new tab
# window handles give 2 tab ids ['id1','id2']
# now i switch 1st tab to 2nd tab by using switch_t0.window() method.using indexing concept
#now i want to open amazon
# here amazon opened in 2nd tab because in before step tab switch from 1st tabto 2nd tab.

#so amazon opened in 2nd tab

#example:

#2Q.in which tab my amazon will opened?

'''driver.get("https://www.instagram.com/")               # 1st insta tab will open
sleep(5)                                               # manually open 5 tabs
a=driver.window_handles
print(a)                                                #print all 6 tab ids ['id1','id2','id3','id4','id5','id6']
print(f"before switch control {driver.current_window_handle}")   #  here it give 1st tab id
driver.switch_to.window(a[5])                          # i switch my control to 6th tab by using indexing
driver.get("https://www.amazon.com/")                  # amazon opened in 6th tab after switched
print(f"after switch control {driver.current_window_handle}") #  here it give 6st tab id

#o/p: amazon opened in 6th tab'''
#------------------------------------------------------------------------------------------------------------------------------

#18: switch_to.new_window():

'''1.it is used to open new tab/new window 
2.till now we opened new tab/window manually.now we opend automatically using this method
3.it accept 1 argument
4.to open new tab i have to give tab as argument ---> 'tab'
   to open new window----> 'window'
5.it return none '''

#syntax : driver.switch_to.new_window('window')

#if u want to open tab. in place of window give 'tab' in syntax

#example:

'''driver.get("https://www.amazon.com/")     # amazon opened in 1st tab
driver.switch_to.new_window('tab')        # my tab will switch to 2nd tab
sleep(3)                                   # pause 3 sec
driver.get("https://www.youtube.com/")    # youtube will open in 2nd tab
'''

#example-2
'''driver.switch_to.new_window('tab')
driver.switch_to.new_window('tab')'''

#we get output as 3 tabs.because 1 is alread opened when chrome is lauched

#example-3

'''driver.switch_to.new_window('window')
sleep(3)
driver.switch_to.new_window('window')
sleep(3)'''

#we get output as 3 windows.because 1 window is alread opened when chrome is lauched

#----------------------------------------------------------------------------------------------------------------------

#19.close():
'''
1.it is used to close recently opened tab
2.no arguments
3.return nothing'''

#syntax: driver.close()

#example-1
'''driver.get("https://www.amazon.com/")
driver.switch_to.new_window('tab')
driver.get("https://www.youtube.com/")
driver.close()
'''
#example-2
'''driver.get("https://www.amazon.com/")
driver.switch_to.new_window('window')
driver.get("https://www.youtube.com/")
driver.close()'''

#example:-3

'''driver.get("https://www.amazon.com/")    #amazon opened in 1 tab
driver.switch_to.new_window('tab')
driver.get("https://www.youtube.com/")    #youtube opened in 2nd tab
driver.switch_to.new_window('window')     # here new window will open
driver.get("https://www.amazon.com/")      #amazon opened in 1st in new window
driver.switch_to.new_window('tab')
driver.get("https://www.youtube.com/")    #youtube opened in 2nd tab in new window
sleep(10)
driver.close()   #o/p : recent tab is getting closed (2nd window youtube is closing)
print(driver.window_handles)   #it give all 4 tabs id's '''

#-------------------------------------------------------------------------------------------------------------------
#20.quit():

'''
1.it is used to close entire browser window
2.it returns nothing
3.accepts no aguments'''

#syntax: driver.quit()

#example-1
'''driver.get("https://www.amazon.com/")
driver.switch_to.new_window('tab')
driver.get("https://www.youtube.com/")
driver.quit()'''

#example: in this example it close both he windows

'''driver.get("https://www.amazon.com/")
driver.switch_to.new_window('window')
driver.get("https://www.youtube.com/")
driver.quit()'''



