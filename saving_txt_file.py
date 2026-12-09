import numpy as np

A = np.array([[90,89,78],[10,19,18],[97,88,98],[45,56,70],[90,34,99]])
np.savetxt("E:/student_marks.csv", A, fmt="%.1f", header="Student marks", footer="Session-2026", delimiter=",")
