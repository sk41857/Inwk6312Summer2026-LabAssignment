import logging 

a = 5
b = 0

try:
  c = a / b
except Exception as e:
  logging.error("Exception occurred", exc_info=True)


import logging 

a = 5 
b = 0
try: 
  c = a / b
except Exception as e: 
  logging.exception("Exception occurred") 




import logging 

logger = logging.getLogger('example_logger') 
logger.warning('This is a warning') 
