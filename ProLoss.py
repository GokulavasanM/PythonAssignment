Totalpurchase=0
Totalsales=0

for i in range(1,8):
    print("day",i)

    buy_quantity=int(input("buy quantity:"))
    buy_price=float(input("buy price:"))

    sell_quantity=int(input("sell quantity:"))
    sell_price=float(input("sell price:"))

    Totalpurchase+=buy_quantity*buy_price
    Totalsales+=sell_quantity*sell_price

print("Total purchase:",Totalpurchase)
print("Total sales:",Totalsales)



if Totalsales>Totalpurchase:
        profit=Totalsales-Totalpurchase
        percent=profit/Totalpurchase*100
        print("Profit :",profit,"%")
        print("Percent:",percent,"%")

elif Totalsales<Totalpurchase:
    loss=Totalpurchase-Totalsales
    percent=loss/Totalpurchase*100
    print("Loss :",loss,"%")
    print("Percent:",percent,"%")

else:
    print("No loss No profit")