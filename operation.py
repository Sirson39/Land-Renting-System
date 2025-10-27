
import datetime
invoice_dir="invoices"

def get_valid_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Error: Please enter a valid integer.")

            

def generate_invoice(action, customer, land, duration, fine, invoice_dir):
    file = open(invoice_dir + "/" +  customer.replace(" ", "_") + "_" + ".txt", "a")
    file.write("\nAction: " + action + "\n")
    file.write("Customer: " + customer + "\n")
    file.write("Land Details:\n")
    file.write("\tKitta: " + str(land['kitta']) + "\n")
    file.write("\tCity: " + land['city'] + "\n")
    file.write("\tDirection: " + land['direction'] + "\n")
    file.write("\tAnna: " + str(land['anna']) + "\n")
    file.write("\tPrice: " + str(land['price']) + "\n")
    file.write("\tDuration: " + str(duration) + " months\n")
    if action == "return" and fine > 0:
        file.write("\tFine: " + str(fine) + "\n")
    file.write("---------------------------------------------------\n")
    file.write("Date: " + datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S') + "\n")
    file.close()


'''
from read import Land_file

INVOICE_DIR = "invoices"

def ensure_invoice_dir_exists():
    try:
        
        with open(INVOICE_DIR, 'r'):
            pass
    except FileNotFoundError:
        
        print("Folder " + INVOICE_DIR + "doesn't exist. First create it.")
def generate_invoice(action, customer, land, duration, fine=0):
    with open("bill.txt", "a") as INVOICE_DIR:
        INVOICE_DIR.write("\nAction: " + action + "\n")
        INVOICE_DIR.write("Customer: " + customer + "\n")
        INVOICE_DIR.write("Land Details:\n")
        INVOICE_DIR.write("\tKitta: " + str(land['kitta']) + "\n")
        INVOICE_DIR.write("\tCity: " + land['city'] + "\n")
        INVOICE_DIR.write("\tDirection: " + land['direction'] + "\n")
        INVOICE_DIR.write("\tAnna: " + str(land['anna']) + "\n")
        INVOICE_DIR.write("\tPrice: " + str(land['price']) + "\n")
        INVOICE_DIR.write("\tDuration: " + str(duration) + " months\n")
        if action == "return" and fine > 0:
            INVOICE_DIR.write("\tFine: " + str(fine) + "\n")
        INVOICE_DIR.write("---------------------------------------------------\n")
        INVOICE_DIR.write(f"\nDate: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

def get_valid_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Error: Please enter a valid integer.")
'''
