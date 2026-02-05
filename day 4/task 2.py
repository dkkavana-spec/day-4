raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]
unique_users = set(raw_logs)
membership_result = "ID05" in unique_users
print(f"is 'ID05' in unique_users? {membership_result}")
original_count = len(raw_logs)
unique_count = len(unique_users)
print(f"original list length: {original_count}")
print(f"unique set length: {unique_count}")
print(f"duplicates removed: {original_count - unique_count}")
print("\nunique set of users IDs:")
print(unique_users)