Land_file = "land.txt"

def read_lands(Land_file):
    lands = []
    files = open(Land_file, "r")
    file = files.readlines()
    for line in file:
        kitta, city, direction, anna, price, status = line.strip().split(", ")
        try:
            kitta = int(kitta)
            anna = float(anna)
            price = float(price)
        except ValueError:
            print("Error: Invalid data")
            continue
        lands.append({
            "kitta": kitta,
            "city": city,
            "direction": direction,
            "anna": anna,
            "price": price,
            "status": status
        })
    files.close()  
    return lands

