What this project does

There are 3 small tasks in this project:

1. Number check
If the number is greater than 7 → print "Hello"
2. Name check
If the name is "John" → print "Hello, John"
Otherwise → print "There is no such name"
3. Array task
From a list of numbers, we print only values that are divisible by 3

Extra (bonus part)
Console input (user types values manually)
Basic error handling for wrong input
Simple unit tests using pytest


Project structure
.
├── main.py
├── utils.py
├── tests
│   └── test_utils.py
├── requirements.txt
└── README.md


How to run
Install dependencies
pip install -r requirements.txt
Run the program
python main.py
Run tests
pytest
Bracket task

Input:

[((())()(())]]

Answer:
No, this is not correct.

Some brackets are not closed properly, so the sequence is invalid.

Fixed version:

[((())()(()))]
