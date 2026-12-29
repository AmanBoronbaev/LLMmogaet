import babel
from babel.dates import format_time,parse_time
from datetime import time
x=time(21,43,15)
for locale in ("en_US","ar_EG","ko_KR"):
 for fmt in ("short","medium"):
  text=format_time(x,format=fmt,locale=locale)
  print(babel.__version__,locale,fmt,repr(text),parse_time(text,format=fmt,locale=locale))
