# Company Customer Support Ticket System

print("====================================================")
print("     Company Customer Support Ticket System")
print("====================================================")

company=input("enter the company name:").strip()
name=input("enter your name:").strip()
email=input("enter your email:").strip()
category=input("enter the complaint category:").strip()
complaint=input("enter you complaint:").strip()

print("\nProcessing Your Complaint.....")

company=company.upper()
email=email.lower()
category=category.lower()
complaint_lower=complaint.lower()

Ticket_id=company[:3]+"001"

refund_position=complaint_lower.find("refund")
order_position=complaint_lower.find("order")

refund_count=complaint_lower.count("refund")
order_count=complaint_lower.count("order")

clean_complaint=complaint_lower.replace("delayed","late")

words=clean_complaint.split()

final_complaint=" ".join("words")

complaint_length=len("final_complaint")


print("\n==========================================")
print("          CUSTOMER SUPPORT TICKET")
print("============================================")

print("\n Ticket id     :",Ticket_id)

print("Company          :",company)
print("Customer Name    :",name)
print("Email            :",email)
print("Category         :",category.upper())

print("\ncomplaint")

print("\n------------------------------------------")
print("             COMPLAINT ANALYSIS")
print("--------------------------------------------")


print("complaint length:",complaint_length)

if refund_position != -1:
    print("Refund Request : YES")
else:
    print("Refund Request : NO")

if order_position != -1:
    print("Ordered Metioned : YES")
else:
    print("Ordered Metioned : NO")



print("Order Count      :", order_count)
print("Refund Count     :", refund_count)

print("\n==========================================")
print("       TICKET CREATED SUCCESSFULLY")
print("============================================")




