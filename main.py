import datetime
import read
import write
import operation



def main():
    Land_file="land.txt"
    bill_file = "bill.txt"
    invoice_dir = "invoices"
    lands = read.read_lands(Land_file)
    

    while True:
        print("\n====================================================================== Techno Property Nepal Land Renting System =======================================================================")
        print("\n1. Renting Lands")
        print("2. Returning Lands")
        print("3. Exit")
        choice = input("\nEnter your choice :")

        if choice == "1":
            print("\n-----------------------------------------------------------------------------Client Information Details---------------------------------------------------------------------------------\n")
            customer = input("Enter your full name: ")
            p_number = input("Enter your contact number: +977 ")
            c_address = input("\nEnter your current address: ")
            e_mail = input("Enter your email address: ")
            
            print("\n----------------------------------------------------------------------------Details Regarding All Lands---------------------------------------------------------------------------------\n")
            index = 1
            for land in lands:
                print(str(index) + ". Kitta: " + str(land['kitta']) + " \t\tCity: " + land['city'] + " \t\tDirection: " + land['direction'] + " \t\tAnna: " + str(land['anna']) + " \t\tPrice: " + str(land['price']) + " \t\tStatus: " + land['status'])
                index += 1
            print()

            total_price = 0
            rented_lands = []

            while True:
                
                kitta = input("\nPlease Enter your preferred land(Kitta): ")

                
                             
                for land in lands:
                    if str(land['kitta']) == kitta and land['status'] == "Available":
                        
                        print("\nAcceptable Kitta Number. Thank you for your entry!")
                        print("..................................................\n")
                        duration = operation.get_valid_int("Enter duration(months) required for the Kitta number " + str(land['kitta']) + ": ")
                        total_price += land["price"] * land["anna"] * duration
                        rented_lands.append((land, duration))
                        land['status'] = "Not Available"
                        break
                else:
                     print("\nThe Kitta number provided is invalid. Kindly review the information and try again.")
                     continue
                

                print("\nDo you want to rent more lands?")    
                rent_more = input("Enter 'y' for Yes & 'n' for No : ").strip().lower()
                if rent_more != 'y':
                    break

                    
            write.write_lands(lands,Land_file)
            write.write_bill_to_file(customer, p_number, rented_lands, bill_file)
            print("\n===================================================================================== Bill ============================================================================================")
            file = open(bill_file, "r")
            print(file.read())
            file.close()
            print("========================================================================================================================================================================================")
            
            
            
            for land, duration in rented_lands:
                operation.generate_invoice("rent", customer, land, duration, 0, invoice_dir)
            print("Total price: " , total_price)
            print("Lands rented successfully!")
               
                   

        elif choice == "2":
            print("\n-----------------------------------------------------------------------------Client Information Details---------------------------------------------------------------------------------\n")
            customer = input("Enter your full name: ")
            c_address = input("Enter your contact number: +977 ")
            p_number = input("\nEnter your current address: ")
            e_mail = input("Enter your email address: ")
            print("\n----------------------------------------------------------------------Details Regarding All Rented Lands--------------------------------------------------------------------------------\n")
            index=1
            for land in lands:
                if land["status"] == "Not Available":
                    print(str(index) + ". Kitta: " + str(land['kitta']) + " \t\tCity: " + land['city'] + " \t\tDirection: " + land['direction'] + " \t\tAnna: " + str(land['anna']) + " \t\tPrice: " + str(land['price']) + " \t\tStatus: " + land['status'])
                    index += 1
            print()

            total_amount=0
            rented_lands = []
                    
            while True:
                kitta_return = input("Enter kitta numbers to return:  ").split(",")
                for kitta in kitta_return:
                    for land in lands:
                        if str(land['kitta']) == kitta and land['status'] == "Not Available":
                    
                        
                           print("\nAcceptable Kitta Number. Thank you for your entry!")
                           print("..................................................\n")
                           duration = int(input("Enter duration (months) for Kitta " + str(land['kitta']) + ": "))
                           land_amount = land['price'] * duration
                           if duration > 1:
                               fine = duration * land['price'] * 0.1
                               land_amount += fine
                               print("\nA fine of " + str(fine) + " has been applied for " + str(duration) + " late month(s) for land with kitta number " + str(kitta) + ".")
                        

                           total_amount += land_amount
                           land['status'] = "Available"
                           rented_lands.append(land)
                           print("Lands returned successfully!")
                           operation.generate_invoice("return", customer, land, duration,fine,invoice_dir)  
                           break
                    
                    else:
                         print("\nThe Kitta number provided is invalid!. Kindly review the information and try again.\n")
                         continue
                    
                
                        
                return_more = input("\nDo you want to return more lands? Enter 'y' for Yes & 'n' for No : ").strip().lower()
                if return_more != 'y':
                    break
                    
            write.write_lands(lands, Land_file)
            write.write_bill_to_file(customer, p_number, rented_lands, bill_file)

            print("\n======================================================================== Invoice ========================================================================")
            file=open(bill_file,"r")
            print(file.read())
            file.close()
            print("================================================================================================================================================")

            
                    

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Error: Invalid choice. Please try again.")


main() 
