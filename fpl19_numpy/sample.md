# FPL19: Sample Input / Output Pairs

## Sample 1 (Standard + Zero & Negative Values)
### Input
6
10 -4 0 8 -2 5

### Output
Max: 10.00
Min: -4.00
Mean: 2.83
Indices 1, 3, 5, ...: [-4.  8.  5.]
Plus 5: [15.  1.  5. 13.  3. 10.]

---

## Sample 2 (All Negative Numbers)
### Input
4
-12 -5 -8 -3

### Output
Max: -3.00
Min: -12.00
Mean: -7.00
Indices 1, 3, 5, ...: [-5. -3.]
Plus 5: [-7.  0. -3. -2.]

---

## Sample 3 (Single Element / Zero Included)
### Input
5
0 2 0 4 0

### Output
Max: 4.00
Min: 0.00
Mean: 1.20
Indices 1, 3, 5, ...: [2. 4.]
Plus 5: [5. 7. 5. 9. 5.]
```[cite: 7]

---

### 2. FPL20: Pandas Filtering and Sorting (`samples.md`)

```markdown
# FPL20: Sample Input / Output Pairs

## Sample 1 (Eligible Students & Tied Marks)
### Input
4
Riya 85 90
Kabir 85 80
Aman 72 78
Neha 90 95

### Output
Neha 90 95
Kabir 85 80
Riya 85 90
Aman 72 78
Total Eligible: 4

---

## Sample 2 (Mixed Eligibility — Marks & Attendance Check)
### Input
4
Arjun 60 75
Simran 92 65
Dev 58 88
Tara 75 75

### Output
Tara 75 75
Arjun 60 75
Total Eligible: 2

---

## Sample 3 (No Eligible Students)
### Input
3
Pooja 55 80
Karan 78 70
Meera 45 60

### Output
No Eligible Students
```[cite: 7]

---

### 3. FPL21: Missing-Value Cleaning and Group Summary (`samples.md`)

```markdown
# FPL21: Sample Input / Output Pairs

## Sample 1 (With Missing Values)
### Input
5
Math 80
Math NA
Science 70
Science 90
Math NA

### Output
Missing Values Filled: 2
Math: 80.00
Science: 80.00

---

## Sample 2 (No Missing Values)
### Input
4
A 10
B 20
A 30
B 40

### Output
Missing Values Filled: 0
A: 20.00
B: 30.00

---

## Sample 3 (Multiple Categories & Missing Entries)
### Input
6
Sales 100
Sales 200
Sales NA
HR 50
HR NA
Sales 150

### Output
Missing Values Filled: 2
HR: 50.00
Sales: 150.00

