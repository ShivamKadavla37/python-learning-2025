class StringException(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        
# try:
#     raise StringException("This is a custom exception for string errors.")
# except StringException as e:
#     print(e)
    
            