what it prints ?
[1]
[1, 2]
[3]
[1, 2, 4]

Why does the list keep growing between calls 1, 2 and 4 ?
Because each time the function append adds and item to the end of the bucket.

Why is the third line just [3]? 
Because it has ", [] " and it means an empty bucket after the value 3 

My fix: 

def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(add_item(1))
print(add_item(2))
print(add_item(3, []))
print(add_item(4))


what it could do in payments API?
It could neglect a transaction 