Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype conversions
>>> #int
>>> int(6)
6
>>> int(7.9)
7
>>> int("vardhini")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("vardhini")
ValueError: invalid literal for int() with base 10: 'vardhini'
>>> int(3+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(3+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(False)
0
>>> 
>>> #float
>>> float(6)
6.0
>>> float(6.7)
6.7
>>> float("vardhini")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float("vardhini")
ValueError: could not convert string to float: 'vardhini'
>>> float(4+5j)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    float(4+5j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
#string
str(6)
'6'
str(5.0)
'5.0'
str("vadhini")
'vadhini'
str(5+7j)
'(5+7j)'
str(True)
'True'
str(False)
'False'

#complex
complex(6)
(6+0j)
comples(4.0)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    comples(4.0)
NameError: name 'comples' is not defined. Did you mean: 'complex'?
complex(5.0)
(5+0j)
complex("vardhini")
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    complex("vardhini")
ValueError: complex() arg is a malformed string
complex(4+6j)
(4+6j)
complex(True)
(1+0j)
complex(False)
0j

#boolean
bool(5)
True
bool(5.0)
True
bool("vardhini")
True
bool(5+7j)
True
bool(True)
True
bool(False)
False
