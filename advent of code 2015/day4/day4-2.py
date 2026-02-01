import hashlib
import time
start_time = time.time()

with open('day4.txt', 'r') as f:
    secret_key = f.read().strip()

    number = 1
    while True:
        
        to_hash = secret_key + str(number)
        
        hash_result = hashlib.md5(to_hash.encode()).hexdigest()
        
        
        if hash_result.startswith('000000'):
            print(f"{number}")
            print(f"Hash: {hash_result}")
            break
        
        number += 1

print("Process finished --- %s seconds ---" % (time.time() - start_time))
