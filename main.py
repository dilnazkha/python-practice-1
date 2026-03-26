name = input("Enter customer name: ")
itemName = input("Enter name of item 1: ")
price = float(input("Enter price of item 1 (KZT): "))
itemName1 = input("Enter name of item 2: ")
price1 = float(input("Enter price of item 2 (KZT): "))
numOfPeople = int(input("Enter number of people: "))
SubTotal = price + price1
tip = SubTotal * 0.1
Total = tip + SubTotal
per_person = Total / numOfPeople
print("="*30 + '\n' + '\t' + "CAFE BILL" + '\n' + '=' * 30 +'\n' + "Customer : " + name + '\n' + itemName + " : " + str(price) + ' KZT' + '\n' + itemName1 + " : "+ str(price1) + ' KZT' + '\n' + '-' * 30 +'\n' + "Subtotal : " + str(SubTotal) + ' KZT' + '\n' + "Tip (10%) : " +  str(tip) + " KZT" + '\n' + "Total : " + str(Total) + " KZT" + '\n' +  "Per person : " + str(per_person) + " KZT" + '\n' + "=" * 30 + '\n' + "Tip included: " + str(tip > 0.0) + '\n' + "Bill over 5000 KZT: " + str(Total > 5000))