def paytm():
    print("pay via paytm")
    
def paypal():
    print("pay via payapal")
    
def bharatpay():
    print("pay via bharatpay")

def paynow(func):
    print("pay now")
    func()
    
paynow(bharatpay)