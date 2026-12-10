# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:27:13 2026

@author: hmosa
"""

def check_Terms(scores:list):
   
     if len(scores)==0:
        raise ValueError('the scores list is empty!!!')
    
     for i in scores:
  
        if isinstance(i, str):
           raise TypeError('amount must be digit!!!')
        elif i<0 or i>21:
            raise ValueError('the scores must be between 0 to 20!!!')
        
def calculate_average(scores:list):
  
    check_Terms(scores)
    total=0
    for numb in scores:
        total = total + numb 
        
    count = 0 
    for numb in scores:
        count = count + 1
        
    
    ave = total / count 
    return ave
    
def get_statistics(scores):
    check_Terms(scores)
    max_num=max(scores)
    min_num=min(scores)
    ave=calculate_average(scores)
    return max_num,min_num,ave


def check_status(average, passing_score=10):
  
    st_='Passed'
    if average<passing_score:
        st_='Rejected'
    return st_
        
#==============================================   
try:
    result=calculate_average([10,20,'u'])
    print(result)
  
except TypeError:
     print('amount  be digit!!!')
except ValueError as e:
     print(e)
  
else: 
     print('Unknown error!!!')
finally: 
     print('It is done')
     
'''
the scores list is empty!!!
It is done
=============================================
   result=calculate_average([10,20,30])
the scores must be between 0 to 20!!!
It is done
==========================================

 result=calculate_average([10,20,'u'])
 amount  be digit!!!
 It is done
 
 
'''

try:
    max_,min_,ave_=get_statistics([10,20,15,14])
    st_=check_status(ave_)
    print(f'Highest Score:{max_}')
    print(f'Lowst Score:{min_}')
    print(f'Average:{ave_}')
    print(f'Status:{st_}')
  
except TypeError:
     print('amount  be digit!!!')
except ValueError as e:
     print(e)
  
else: 
     print('Unknown error!!!')
finally: 
     print('It is done')
     
     
'''
Highest Score:20
Lowst Score:10
Average:14.75
Status:Passed
Unknown error!!!
It is done

'''