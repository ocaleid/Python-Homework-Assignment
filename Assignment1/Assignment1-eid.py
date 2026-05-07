coffee_count = 2
coffee_price= 25
coffee_total=coffee_price*coffee_count

cake_count = 1
cake_price= 40
cake_total=cake_price*cake_count

water_count = 3
water_price= 10
water_total=water_price*water_count

total=coffee_total+cake_total+water_total

points=40

print("=============================")
print("coffee:", coffee_count, "*", coffee_price, "=",coffee_total )
print("cake:", cake_count, "*", cake_price, "=", cake_total)
print("water:", water_count, "*", water_price, "=", water_total)
print("=============================")


print("\nTotal is:" , total, "\n")


coffee_price+=5

print("=============================")
print("total is greater than 100 =>", total>100)
print("total equals 120 =>", total==120)
print("=============================")


points+=20
points-=10
points*=2

print("points=",points, "\n")
print("VIP customer:", points>=100)
print("customer can get free delivery:",total>150 or points>=100)
print("=============================")