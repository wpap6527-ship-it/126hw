import random
class integer:
    def __init__(self):
        self.integer={'1':'I',
                     '2':'II',
                     '3':'III',
                     '4':'IV',
                     '5':'V'}
    def quiz (self):
     while(True):
      integer,color=random.choice(list(self.integer.items()))
      print("what is the color {}".format(integer))
      user_answer=input()
      if(user_answer.lower()==color):
         print("correct anwer")
      else:
         print("wrong answer")
      option=int(input("enter 0 if you want ot add another flashback otherwise enter 1 "))
      if (option):
          break 
      
print("welcome to roman number quiz")
fq=integer()
fq.quiz()