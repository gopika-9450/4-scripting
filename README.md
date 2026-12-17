
# Task 4 - Scripting

This repository contains two programs written in Bash and Python. Both programs accept a name as a command-line argument and display a greeting along with the current date and time based on the system's timezone.

## 1. Bash Script

### File
`hello.sh`

### Is Bash interpreted or compiled?

Bash is an interpreted scripting language. The Bash interpreter reads and executes the commands in the script.

### How to Run

Give execution permission:

```bash
chmod +x hello.sh
```

Execute the script:

```bash
./hello.sh Gopika
```

Alternatively:

```bash
bash hello.sh Gopika
```

### Sample Output

```text
Hello Gopika, right now the time is 2026-12-16 13:23:00 IST
```

## 2. Python Script

### File
`hello.py`

### Is Python interpreted or compiled?

Python is generally considered an interpreted language. Python source code is first compiled into bytecode, which is executed by the Python Virtual Machine.

### How to Run

Execute the script using Python 3:

```bash
python3 hello.py Gopika
```

### Sample Output

```text
Hello Gopika, right now the time is 2026-12-16 13:23:00 IST
```

## 3. Features

- Accepts a name through command-line arguments.
- Displays a personalized greeting.
- Displays the current date and time.
- Uses the system's local timezone.
- Implemented using Bash and Python.

## Author

Gopika
