name=input("enter your name:")
price=0
price_list=[]
total_amount=0
final_amount=0
item_list=[]
quantity_list=[]
plist=[]
option=input("enter your option press 1 for lists 2 for exit: ")
lists='''
    RICE                50/KG,
    WHEAT FLOUR         40/KG,
    OATS                60/KG,
    MASOOR DAL          100/KG,
    MILK                40/LITERE,
    BROCOLI             80/PIECE,
    JAGGERY             70/KG,
    SUGAR               40/KG .                                              
       '''
while True:
    if option=='2':
        print("THANK YOU FOR SHOOPING")
        break
    elif option =='1':
        print(lists)
        
        while True:
            choice=input("enter your choice press 1 for shoppping && 2 for exit:")
            if choice=='2':
                print("THANK YOU FOR SHOPPING ")
                break
            elif choice=='1':
                items={'rice':50,'masoor dal':100,  'brocoli':80, 'jagggery':70, 'wheatflour':40,'sugar':40,'oats':60}
                item =input("enter your item :").lower()
                while True:
                    quantity_input=input("enter your quantity:")
                    if quantity_input.isdigit():
                        quantity=int(quantity_input)
                        break
                    else:
                        print("enter a valid numeric number")
                if item in items:
                    price= quantity* items[item]
                    price_list.append((item,items[item],quantity,price))
                    total_amount+=price
                    item_list.append(item)
                    quantity_list.append(quantity)
                    plist.append(price)
                else:
                    print("selected item is not available.Sorry for inconvieninence")       
        if total_amount>0:
            CGST=(total_amount* 15)/100
            SGST=(total_amount*10)/100
            final_amount=CGST+SGST+total_amount                        
            print('='*40 ,'MORE SUPER MARKET) ','='*40)
            print('PLACE                NELLORE')
            print(f"name:{name}   ")                   
            print('-'*80)
            print(f"sno      item                 quantity                                       price  ")
            for i in range(len(price_list)):
                print(f"{i}     {item_list[i]}        {quantity_list[i]}    {plist[i]}   ")
            print('-'*80)
            print(f"totalprice                              {total_amount}")
            print(f"CGST                                       {CGST}")
            print(f"SGST                                      {SGST}")
            print(f"final price                              {final_amount}")    
            print(80*'-')
            print("THANK YOU SHOPPING && VISIT AGAIN  ")
            print('-'*80)
            break
        