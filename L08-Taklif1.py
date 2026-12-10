# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 16:18:04 2026

@author: hmosa
"""
def check_Terms(balance:int,amount:int):
    '''
    Parameters
    ----------
    balance : int
        Account balance digit.
    amount : int
        Withdrawal amount.

    Returns
    -------
    This function checks the input and output terms.
    '''
    if amount<0:
        raise ValueError('amount is below of zero!!!')
    
    #if type(balance)==str
    if isinstance(balance,str):
        raise TypeError('balance must be digit!!!')
    
    if isinstance(amount, str):
        raise TypeError('amount must be digit!!!')
        
        
    if amount>balance:
        raise ValueError('balance is insufficent!!!')
        
def deposit(balance:int,amount:int):
    '''
    SUMMARY.

    Parameters
    ----------
    balance : int
        Account balance digit.
    amount : int
        Withdrawal amount.

    Returns
    -------
    TYPE
        this function calculated the deposit.
    '''
    check_Terms(balance, amount)
  
    new_balance = balance + amount
    return new_balance 

def withdraw(balance:int,amount:int):
    check_Terms(balance, amount)

    new_balance = balance - amount 
    return new_balance

def transfer(balance:int,amount:int,fee:int=500):
    check_Terms(balance, amount)
    new_balance = balance - amount 
    new_amount=amount+fee
    return new_balance,new_amount,amount    
        




try:
    result=deposit(10000, 50000)
    print(result)
 
except TypeError:
    print('amount must be digit!!!')
except ValueError:
    print('balance is insufficent!!!')
 
else: 
    print('Unknown error!!!')
finally: 
    print('It is done')



'''
result=deposit(10000, 50000) #ValueError: balance is insufficent!!!
balance is insufficent!!!
It is done
'''

try:
    result=withdraw(balance=10000, amount=500)
    print(result)
 
except TypeError:
    print('amount must be digit!!!')
except ValueError:
    print('balance is insufficent!!!')
 
else: 
    print('Unknown error!!!')
finally: 
    print('It is done')
    
'''
5000
Unknown error!!!
It is done
'''

try:
    new_balance,fee,amount=transfer(10000,500,300)
    print(f'Initial balance:{amount}')
    print(f'new balance:{new_balance}')
    print(f'transaction amount:{fee}')
 
except TypeError:
    print('amount must be digit!!!')
except ValueError:
    print('balance is insufficent!!!')
 
else: 
    print('Unknown error!!!')
finally: 
    print('It is done')
    
'''
Initial balance:500
new balance:9500
transaction amount:800
Unknown error!!!
It is done

'''