
#2. Product Inventory 
#• Create a dictionary containing product names and quantities. 
#• Allow the user to purchase products. 
#• Reduce the available quantity. 
#• Display products that are out of stock. 

def fun1():
    product={
        "Pencil" : 20,
        "pen" : 30,
        "eraser" : 10,
        "sharperner" :5,
        "rular" : 25
    }
    print(f"product={product}")
    print("1.pencil")
    print("2.pen")
    print("3.eraser")
    print("4.sharpener")
    print("5.rular")
    purchase=(input("enter product to purchase it:"))
    
    quantity=int(input("enter product to purchase it:"))
    

        
    
    if purchase=='Pencil':
        if 20>quantity:    
         total=20-quantity
         print("total quantity of pencil is :",{total})
        else:
         print("out of stock")

    elif purchase=='Pen':
        if 30>quantity:
    
         total=30-quantity
         print("total quantity of pen is:",{total})
        else:
         print("out of stock")


    elif purchase=='eraser':
        if 10>quantity:  
         total=10-quantity
        
         print("total quantity of eraser is:",{total})
        else:
         print("out of stock")

    elif purchase=='sharpner':
        if 5>quantity:  
         total=5-quantity
         print("total quantity of sharpener is:",{total})
        else:print("out of stock")

    elif purchase=='rular':
        if 25>quantity:  
         total=25-quantity
         print("total quantity of rular is:",{total})
        else:
         print("out of stock")



fun1()





    