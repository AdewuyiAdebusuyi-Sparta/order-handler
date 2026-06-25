import sys
import json

times_ordered = {}
# for each table number we need another dict
if len(sys.argv) == 2:
    order_file = sys.argv[1]
    with open(sys.argv[1]) as file:
        tables = json.load(file)
        for table_key, table_values in tables.items():
            times_ordered[table_key] = dict()
            for order in table_values:
                if times_ordered[table_key].get(order):
                    times_ordered[table_key][order] +=1
                else:
                    times_ordered[table_key][order] = 1
print(times_ordered)