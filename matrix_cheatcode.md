# 📘 Matrix Operations Cheat Sheet

This cheat sheet summarizes common matrix operations with:

- Mathematical definitions
- Concrete examples
- NumPy implementations

---

## 🔹 Matrix Addition

**Definition:**
\[ C = A + B \quad \text{where } C*{ij} = A*{ij} + B\_{ij} \]

**Example:**
\[
A = \begin{bmatrix}1 & 2 \\ 3 & 4\end{bmatrix}, \quad B = \begin{bmatrix}5 & 6 \\ 7 & 8\end{bmatrix} \Rightarrow A + B = \begin{bmatrix}6 & 8 \\ 10 & 12\end{bmatrix}
\]

**NumPy:**

```python
import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
C = A + B
```

---

## 🔹 Matrix Subtraction

**Definition:**
\[ C = A - B \quad \text{where } C*{ij} = A*{ij} - B\_{ij} \]

**NumPy:**

```python
C = A - B
```

---

## 🔹 Scalar Multiplication

**Definition:**
\[ B = \lambda A \quad \text{where } B*{ij} = \lambda A*{ij} \]

**Example:**
\[
2A = \begin{bmatrix}2 & 4 \\ 6 & 8\end{bmatrix}
\]

**NumPy:**

```python
B = 2 * A
```

---

## 🔹 Matrix Multiplication

**Definition:**
\[ C = A B, \quad C*{ij} = \sum*{k=1}^{n} A*{ik} B*{kj} \]

- \( A: m \times n, B: n \times p, C: m \times p \)

**Example:**
\[
A = \begin{bmatrix}1 & 2 \\ 3 & 4\end{bmatrix},\quad B = \begin{bmatrix}2 & 0 \\ 1 & 2\end{bmatrix} \Rightarrow AB = \begin{bmatrix}4 & 4 \\ 10 & 8\end{bmatrix}
\]

**NumPy:**

```python
C = np.dot(A, B)
# or
C = A @ B
```

---

## 🔹 Transpose

**Definition:**
\[ A^T*{ij} = A*{ji} \]

**Example:**
\[
A = \begin{bmatrix}1 & 2 \\ 3 & 4\end{bmatrix} \Rightarrow A^T = \begin{bmatrix}1 & 3 \\ 2 & 4\end{bmatrix}
\]

**NumPy:**

```python
A_T = A.T
```

---

## 🔹 Determinant (Square Matrix Only)

**Definition:** For \( A \in \mathbb{R}^{n \times n} \), \( \det(A) \) is a scalar.

**NumPy:**

```python
from numpy.linalg import det
det_A = det(A)
```

---

## 🔹 Inverse (If Invertible)

**Definition:**
\[ AA^{-1} = I \]

**NumPy:**

```python
from numpy.linalg import inv
A_inv = inv(A)
```

---

## 🔹 Identity Matrix

**Definition:** \( I\_{n} \) is an \( n \times n \) matrix with 1's on the diagonal.

**NumPy:**

```python
I = np.eye(3)  # 3x3 identity
```

---

## 🔹 Eigenvalues and Eigenvectors

**Definition:**
\[ Av = \lambda v \]

**NumPy:**

```python
from numpy.linalg import eig
eigenvalues, eigenvectors = eig(A)
```

---

## 🔹 Rank

**Definition:** Maximum number of linearly independent row or column vectors.

**NumPy:**

```python
np.linalg.matrix_rank(A)
```

---

## 🔹 Trace

**Definition:** Sum of diagonal elements.
\[ \text{tr}(A) = \sum*i A*{ii} \]

**NumPy:**

```python
np.trace(A)
```

---

## 🔹 Norm (Frobenius)

**Definition:**
\[ \|A\|_F = \sqrt{\sum_{i,j} A\_{ij}^2} \]

**NumPy:**

```python
np.linalg.norm(A, 'fro')
```

---

## 🧠 Tip:

Use `np.set_printoptions(precision=3, suppress=True)` to clean up matrix output.

---

## 🧪 Bonus: Solve System of Linear Equations

Solves \( Ax = b \)

```python
x = np.linalg.solve(A, b)
```

---

Happy Computing 🧮
