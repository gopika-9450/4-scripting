
#!/usr/bin/env python3

import sys
from datetime import datetime

name = sys.argv[1]

current_time = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")

print(f"Hello {name}, right now the time is {current_time}")
