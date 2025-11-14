import csv
import random
from datetime import date, timedelta

def random_date():
    start = date.today() - timedelta(days=365)
    end = date.today()
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

N = 30

with open('users.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id','name','email','created_at'])
    for i in range(1, N+1):
        w.writerow([i, f"User{i}", f"user{i}@example.com", random_date()])

cats = ["Electronics","Clothing","Home","Toys","Books"]
with open('products.csv','w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['id','name','category','price'])
    for i in range(1, N+1):
        w.writerow([i, f"Product{i}", random.choice(cats), round(random.uniform(5,500),2)])

with open('orders.csv','w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['id','user_id','order_date','total_amount'])
    for i in range(1, 21):
        w.writerow([i, random.randint(1,N), random_date(), 0.0])

with open('order_items.csv','w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['id','order_id','product_id','quantity','item_price'])
    oi = 1
    for order_id in range(1,21):
        for _ in range(random.randint(1,3)):
            w.writerow([oi, order_id, random.randint(1,N), random.randint(1,5), round(random.uniform(5,500),2)])
            oi += 1

with open('reviews.csv','w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['id','user_id','product_id','rating','review_text','created_at'])
    for i in range(1,40):
        w.writerow([i, random.randint(1,N), random.randint(1,N), random.randint(1,5), f"Review {i}", random_date()])

print("CSV files created!")
