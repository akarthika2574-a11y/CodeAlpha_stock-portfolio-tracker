import csv

print("\nYou enter details of the stocks they have purchased,such as stock name,quantity and purchase price")

dict1={"apple":120,"orange":67,"pineapple":90,"grapse":80,"mango":55}

dict2=[]

total_amount=0

print("\nAvailable items:",",".join(dict1.keys()))

while True:
       
       item=input("\nenter your item or exit: ").lower()

       if item=="exit":
              
              break
       
       if item not in dict1:
              
              print("\nitem not available")

              continue
       
       quantity=int(input("\nEnter your quantity: "))

       price=dict1[item]

       amount=price*quantity

       total_amount+=amount

       print("\nyour amount is",amount)

       dict2.append({"Product":item,"Quantity":quantity,"Amount":amount,"Total_amount":total_amount})

if dict2:       
  
  with open("your_invesment.csv","w",newline="") as file:
    
    writer=csv.DictWriter(file,fieldnames=["Product","Quantity","Amount","Total_amount"])

    writer.writeheader()

    writer.writerows(dict2)

  print("\nYour data stored in csv file")

  print("\ntotal amount: ",amount)

else:
  
  print("\n No items selected")
    