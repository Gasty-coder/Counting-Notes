amount = int(input("Please enter the amount of money you want to withdraw."))

note1 = amount//100
note2 = (amount%100)//50
note3 = ((amount%100)%50)//10

print("Notes of 100 dollar" , note1)
print("Notes of 50 dollar" , note2)
print("Notes of 10 dollar" , note3)