def largest_no():
 
     list=[1,2,3,4,5]
     smaller=list[0]
     for i in range(0,5,1):
        if smaller<list[i]:
         min=smaller

        else:
            smaller=list[i] 
     print(f"the smaller no. is: {smaller}")
largest_no()