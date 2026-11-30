
# NumPy Array Analyzer

## FPL19 - Lab 4

### Project Description
NumPy Array Analyzer is a Python program that takes a list of integers and performs different operations using the NumPy library.

### Features
1. Creates a NumPy array from user input.
2. Finds the maximum element.
3. Finds the minimum element.
4. Calculates the mean with exactly two decimal places.
5. Displays elements at indices 1, 3, 5, etc. using slicing.
6. Adds 5 to every element using vectorized operations.

### Technologies Used
- Python 3
- NumPy
- VS Code
- Git and GitHub

### Sample Test Cases

#### Test Case 1: Positive Numbers

Input:
```text
5
10 20 30 40 50
```

Output:
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

#### Test Case 2: Negative Numbers and Zero

Input:
```text
5
-5 0 5 10 15
```

Output:
```text
Maximum: 15
Minimum: -5
Mean: 5.00
Elements at indices 1, 3, 5, ...: [ 0 10]
Array after adding 5: [ 0  5 10 15 20]
```

#### Test Case 3: Only Negative Numbers

Input:
```text
4
-10 -20 -30 -40
```

Output:
```text
Maximum: -10
Minimum: -40
Mean: -25.00
Elements at indices 1, 3, 5, ...: [-20 -40]
Array after adding 5: [ -5 -15 -25 -35]
```

### How to Run

Install NumPy:
```bash
python3 -m pip install numpy
```

Run the program:
```bash
python3 array_analyzer.py
```

### Author
Harsh Raj

### Repository
https://github.com/harshx0x/NumPy-Array-Analyzer
