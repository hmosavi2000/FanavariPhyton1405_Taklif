# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 16:27:41 2026

@author: hmosa
"""
import random
players = ["Ali", "Sara", "Reza", "Amir", "Neda"]
random.shuffle(players)
print(players) #['Amir', 'Sara', 'Ali', 'Neda', 'Reza']

#=============================================
playerScore={}
for name in players:
    d=[]
    count=0
    for i in range(0,3):
        tas = random.randint(1,6)
        d.append(tas)
        count=count+tas
    playerScore[name]=d,count    
    
print('===== Dice Tournament =====')
for name,(tas,count) in playerScore.items():
    print(f'{name}:{tas} -> Score:{count}')

#================================================
tcount=0

FWinner=[]
for name,(tas,count) in playerScore.items():
   if count>=tcount:
       tcount=count
       FWinner.append(name)
       
if len(FWinner)>1:
    a=random.choice(FWinner)
    print(f'Winner:{a}')
else:
    print(f'Winner:{FWinner}')
#================================================
p=random.uniform(100,500)
print(f'Winner Prize:${p}')
#================================================
ab=random.choice(players)
print(f'Lucky player: {ab}')
#================================================
prize=['Gold','Silver','Bronz']
ap=random.choices(prize,weights=[5,25,70],k=1)
print(f'Lucky prize:: {ap}')


'''
['Reza', 'Sara', 'Neda', 'Ali', 'Amir']
===== Dice Tournament =====
Reza:[3, 3, 6] -> Score:12
Sara:[1, 2, 2] -> Score:5
Neda:[4, 4, 4] -> Score:12
Ali:[1, 3, 6] -> Score:10
Amir:[3, 3, 1] -> Score:7
Winner:Neda
Winner Prize:$131.5719543854565
Lucky player: Amir
Lucky prize:: ['Bronz']
'''