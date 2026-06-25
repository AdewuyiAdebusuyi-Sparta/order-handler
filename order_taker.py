import sys
import json

order_file = sys.argv[1]
with open(order_file, 'r') as file:
    orders = json.load(file)
temp_str = ''
table_number = "Table #"+sys.argv[2]

unclean_orders = sys.argv
unclean_orders.pop(0)
unclean_orders.pop(0)
unclean_orders.pop(0)

if not orders.get(str(table_number)):
    orders[table_number] = list()

for item in unclean_orders:
    if item[-1] == ',':
        temp_str = temp_str+" "+item[:-1]
        if temp_str[0] == ' ': temp_str = temp_str[1:]
        orders[str(table_number)].append(temp_str)
        temp_str = ''
    else:
        temp_str = temp_str+" "+item

if temp_str[0] == ' ': temp_str = temp_str[1:]
orders[str(table_number)].append(temp_str)

with open('order.json', 'w') as file:
    json.dump(orders, file)

#file.writelines for iteration, can't do seperators
