from datetime import datetime
Land_file = "land.txt"
bill_file="bill.txt"


def write_lands(lands, Land_file):
    file = open(Land_file, 'w')
    
    for land in lands:
    
        line = (
             str(land['kitta']) + ", " +
             land['city'] + ", " +
             land['direction'] + ", " +
             str(land['anna']) + ", " +
             str(land['price']) + ", " +
             land['status'] + "\n"
        )
    
    
        file.write(line)
    file.close()
    
def write_bill_to_file(customer, p_number, bills, bill_file):
    grand_total = 0
    today_date_and_time = datetime.now()

    file = open(bill_file,"w")
    file.write("\n")
    file.write("\t \t \t \t \t \t \t \t \t \t  TECHNO PROPERTY NEPAL ")
    file.write("\n")
    file.write("\t \t \t \t \t \t \t \t  Kamalpokhari, Kathmandu | Phone No: 9811112255 ")
    file.write("\n")
    file.write("----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    file.write("Client Details are:")
    file.write("\n----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    file.write("\nName of the Costumer:" + str(customer))
    file.write("\nContact number: " + str(p_number))
    file.write("\nDate and time of purchase: " + str(today_date_and_time))
    file.write("\n----------------------------------------------------------------------------------------------------------------------------------------------------------------")
    file.write("\n")
    file.write("\nLand Rent Detail are:")
    file.write("------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    file.write("LandID \t City \t\tDirection \tPrice  \t\tRented Month \t\tTotal Price")
    file.write("-------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    for each in bills:
        file.write("\t".join([str(item) for item in each]))
        file.write("\n")
    file.write("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    file.write("\nGrand Total: " + str(grand_total))
    file.write("\n")
    file.close()
    
    

