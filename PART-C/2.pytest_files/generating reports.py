#generating repoerts:-

#repoerts?????
#in reports we will be having
#if it is failed what is the error
#how many testcases failed
#how many passed
#how much time it took execute one test case

#thise details we get in reports

#to generate a report we should install html plugin
#to install:- pip install pytest-html  (in terminal)
#in python package:- pytest-

#after installation:-
#to generate reports
'''
1.right click on the file ---->open in terminal
2.type the command ----->pytest test_filename.py -vs --html="filename.html"'''

#filename.html :- here we can give new file name our wish we can give anything
#ok whatever the filename we gave in command in that file report will generate is it mam?


#how to execute:-
#take any  random file.in that file terminal pass this above command
#exmaple:-  py -m pytest test_cbt.py -vs --html="sample.html"
#now report generated in sample.html