# alternating-power-differences

Alternating Power Differences (APD) on the Symmetric Group
Exact Computation & Verification Tool for APD on (S_n)
This repository provides a Python program for computing theAlternating Power Differences (APD) normalized over the symmetric group:
[T(n,m) = \frac{\mathrm{APD}_m(\mathrm{fix})}{n!},]
where (\mathrm{fix}(\sigma)) is the number of fixed points of a permutation.
All values for (n \le 10) are computed by full enumeration(up to ( |S_{10}| = 3,628,800 ) permutations).

🔍 Purpose of This Program
	•	Numerical verification of the Factorial Theorem for APD
	•	Automatic generation of the APD triangle (T(n,m))
	•	Output of publication-quality LaTeX booktabs tables
	•	Exploration and discovery of new links (e.g., with OEIS A060719)
It is immediately usable for research in algebraic combinatorics,symmetric group statistics, PTE-type problems, and fixed-point distributions.

📂 Contents
	•	apd_normalized(n, max_m)Returns the normalized APD values (T(n,m)).
	•	verification_table()Verifies the structure“first non-zero term = 1 at position m = n−1.”
	•	print_booktabs_table()Outputs a ready-to-copy LaTeX table.
	•	main()Runs full enumeration for (n = 2) to (10).

▶️ How to Run
python3 apd.py
The script prints:
	•	A verification table for APD
	•	A LaTeX booktabs table for direct use in publications

📊 Example Output
Verification of Factorial Theorem (n ≤ 10, full enumeration)
 n | first non-zero | value | sequence (m=1..12)
 2 | m=1 (=1) ✓ |     1 | 1, -1, 1, -1, ...
 3 | m=2 (=2) ✓ |     1 | 0, 1, -1, 1, ...
 4 | m=3 (=3) ✓ |     1 | 0, 0, 1, -1, ...

🧪 Mathematical Background
APD concerns alternating-sign power sums
[\sum_{\sigma\in S_n} \mathrm{sgn}(\sigma), f(\sigma)^m,]
which collapse in a remarkable way.
The script numerically confirms:
	•	The first non-zero term always occurs at (m = n - 1)
	•	The value at that position is exactly (+1)
a structure known as the Factorial Theorem.

📄 License
MIT License

👤 Author
Kenichi Takemura
