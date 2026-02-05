contacts = {
    "alice":"1234567890",
    "bob" : 9876543210,
    "charlie":"5555555555"
}
contacts["david"] = "9999999999"
contacts["bob"] = 1111111111
print("lookup 'alice';",contacts.get("alice","contact not found"))
print("lookup 'eve';",contacts.get("eve","contact not found"))
print("\nall contacts;")
for name,phone in contacts.items():
    print(f"contact: [{name}] | phone: [{phone}]")
print("\nprogram executed succesfully.")
