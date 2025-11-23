import time
from datetime import datetime

time = time.time()
print(f"Seconds since January 1, 1970: {time:,.4f} or {time:.2e} in scientific notation")

date = datetime.now()
print(date.strftime("%b %d %Y"))