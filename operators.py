# Write a program to calculate the total bill after applying a discount.

# Requirements:
# - Product price = ₹2,500.
# - Quantity = 4.
# - Discount = 10%.
# - GST = 18% on the discounted amount.

product_price = 2500 
quantity = 4
discount_percentage = 10
gst_percentage = 18

total_price = product_price * quantity
discount_amount = (discount_percentage / 100) * total_price
discounted_price = total_price - discount_amount
gst_amount = (gst_percentage / 100) * discounted_price
final_bill = discounted_price + gst_amount
print("Total Bill after applying discount and GST: ₹", final_bill)