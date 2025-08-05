Sure! Below is an **extensive NumPy cheat sheet** in **Markdown (`.md`) format**. This includes function names, descriptions, syntax, and examples — all in raw text so you can copy it directly into a `.md` file.

---

````md
# NumPy Cheat Sheet

## Table of Contents

- [1. Array Creation](#1-array-creation)
- [2. Array Attributes](#2-array-attributes)
- [3. Indexing & Slicing](#3-indexing--slicing)
- [4. Array Manipulation](#4-array-manipulation)
- [5. Mathematical Functions](#5-mathematical-functions)
- [6. Linear Algebra](#6-linear-algebra)
- [7. Random Module](#7-random-module)
- [8. Useful Utilities](#8-useful-utilities)

---

## 1. Array Creation

### `np.array`

```python
np.array([1, 2, 3])
```
````

### `np.zeros`

```python
np.zeros((2, 3))  # 2x3 array of zeros
```

### `np.ones`

```python
np.ones((2, 3))
```

### `np.full`

```python
np.full((2, 3), 7)
```

### `np.eye`

```python
np.eye(3)  # 3x3 identity matrix
```

### `np.arange`

```python
np.arange(0, 10, 2)  # [0, 2, 4, 6, 8]
```

### `np.linspace`

Evenly spaced numbers over a specified interval.

```python
np.linspace(0, 1, 5)  # [0. , 0.25, 0.5 , 0.75, 1.]
```

### `np.logspace`

Logarithmically spaced values.

```python
np.logspace(1, 3, 3)  # [10., 100., 1000.]
```

### `np.meshgrid`

Coordinate matrices from coordinate vectors.

```python
x = np.array([1, 2])
y = np.array([3, 4])
X, Y = np.meshgrid(x, y)
```

---

## 2. Array Attributes

### `ndarray.shape`

```python
arr.shape  # dimensions
```

### `ndarray.ndim`

```python
arr.ndim  # number of dimensions
```

### `ndarray.size`

```python
arr.size  # total number of elements
```

### `ndarray.dtype`

```python
arr.dtype  # data type
```

### `ndarray.itemsize`

```python
arr.itemsize  # size of one element in bytes
```

---

## 3. Indexing & Slicing

### Basic Indexing

```python
arr[0], arr[-1]
arr[1:3]
```

### Multidimensional Indexing

```python
arr[1, 2]
arr[:, 1]
arr[1, :]
```

### Boolean Indexing

```python
arr[arr > 0]
```

### Fancy Indexing

```python
arr[[0, 2, 3]]
```

---

## 4. Array Manipulation

### `np.reshape`

```python
np.reshape(arr, (2, 3))
```

### `np.ravel`

Flatten array.

```python
arr.ravel()
```

### `np.transpose`

```python
arr.T
```

### `np.concatenate`

```python
np.concatenate([a, b], axis=0)
```

### `np.vstack`, `np.hstack`

```python
np.vstack([a, b])
np.hstack([a, b])
```

### `np.split`, `np.array_split`

```python
np.split(arr, 2)
np.array_split(arr, 3)
```

---

## 5. Mathematical Functions

### Arithmetic

```python
np.add(a, b)
np.subtract(a, b)
np.multiply(a, b)
np.divide(a, b)
np.power(a, 2)
```

### Aggregate

```python
np.sum(arr)
np.mean(arr)
np.std(arr)
np.var(arr)
np.min(arr)
np.max(arr)
np.median(arr)
np.percentile(arr, 90)
np.cumsum(arr)
np.cumprod(arr)
```

### Trigonometric

```python
np.sin(arr)
np.cos(arr)
np.tan(arr)
np.arcsin(arr)
```

### Exponent and Log

```python
np.exp(arr)
np.log(arr)
np.log10(arr)
```

---

## 6. Linear Algebra

### `np.dot`

```python
np.dot(a, b)
```

### `np.matmul`

```python
np.matmul(a, b)
```

### `np.linalg.inv`

```python
np.linalg.inv(matrix)
```

### `np.linalg.det`

```python
np.linalg.det(matrix)
```

### `np.linalg.eig`

```python
np.linalg.eig(matrix)
```

### `np.linalg.svd`

```python
np.linalg.svd(matrix)
```

---

## 7. Random Module

### `np.random.rand`

Uniform \[0, 1)

```python
np.random.rand(2, 3)
```

### `np.random.randn`

Standard normal distribution.

```python
np.random.randn(3, 3)
```

### `np.random.randint`

```python
np.random.randint(0, 10, (3, 3))
```

### `np.random.choice`

```python
np.random.choice([1, 2, 3], size=4)
```

### `np.random.seed`

```python
np.random.seed(42)
```

---

## 8. Useful Utilities

### `np.where`

```python
np.where(arr > 0, 1, 0)
```

### `np.unique`

```python
np.unique(arr)
```

### `np.isnan`, `np.isinf`

```python
np.isnan(arr)
np.isinf(arr)
```

### `np.clip`

```python
np.clip(arr, 0, 1)
```

### `np.all`, `np.any`

```python
np.all(arr > 0)
np.any(arr < 0)
```

### `np.argsort`, `np.argmin`, `np.argmax`

```python
np.argsort(arr)
np.argmin(arr)
np.argmax(arr)
```

---

> **Note:** Don't forget to `import numpy as np` before using any of these functions.

```

---

Let me know if you want a downloadable `.md` version or want a second cheat sheet on **matplotlib**, **pandas**, or **scipy**.
```
