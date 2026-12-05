def loan_payment(principal,loan_tenure):
    monthly_rate = 0.06/12
    num_payments = loan_tenure * 12
    monthly_installment = (principal*monthly_rate)/(1-(1+monthly_rate)**(-num_payments))
    return monthly_installment
if __name__ == "__main__":
    principal = float(input())
    loan_tenure = int(input())
    monthly_payment = loan_payment(principal, loan_tenure)
    print(f"Monthly installment: {monthly_payment:.2f}")