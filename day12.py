c_ans=0
w_ans=0
Q=input("what is capital of india?").lower()
print(Q,"after lower")
if Q== "delhi":
    c_ans+=1
    print("correct answer")
else:
    w_ans+=1
    print("wrong answer")
    Q=input("what is capital of andhra pradesh?").lower()
    print(Q,"after lower")
if Q == "amaravati":
   c_ans+=1
   print("correct answer")
else:
    w_ans+=1
    print("total correct answers are",c_ans)
    print("total wrong answers are",w_ans)
