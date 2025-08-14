turn = 'X'
choiceList = []
choiceArr = ['1','2','3','4','5','6','7','8','9']
winner = [[0,1,2],[0,4,8],[0,3,6],[1,4,7],[2,5,8],[3,4,5],[6,7,8],[2,4,6]]
print(choiceArr[0],"\t",choiceArr[1],"\t",choiceArr[2],"\n",choiceArr[3],"\t",choiceArr[4],"\t",choiceArr[5],"\n",choiceArr[6],"\t",choiceArr[7],"\t",choiceArr[8])
def checkResult():
     for i in winner:
          if choiceArr[i[0]] == choiceArr[i[1]] == choiceArr[i[2]]:
               print(choiceArr[i[0]], " is the winner!")
               return True
     return False
def updateDisplay():
   print(choiceArr[0],"\t",choiceArr[1],"\t",choiceArr[2],"\n",choiceArr[3],"\t",choiceArr[4],"\t",choiceArr[5],"\n",choiceArr[6],"\t",choiceArr[7],"\t",choiceArr[8])
while 1:
  choice = int(input('Enter your choice: '))
  if choice >=1 and choice <=9:
     if choiceArr[choice-1] in ['X','O']:
        print("Choice already made!")
     else:
         choiceList.append(choice)
         choiceArr[choice-1] = turn
         turn = 'O' if turn == 'X' else 'X'
         updateDisplay()
         if checkResult():
              break
         else:
             if all(x in ['X','O'] for x in choiceArr):
                print("It's a draw!")
  else:
       print("Invalid choice!")