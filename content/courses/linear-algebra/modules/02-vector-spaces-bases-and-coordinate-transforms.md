# Vector spaces, bases, and coordinate transforms

A vector is the geometric object being described; a coordinate list is one way to represent it after choosing a basis. The same geometric vector can therefore have different coordinate values in different bases. This distinction is central in geometry, robotics, mechanics, and data analysis: transformations may rotate a vector, change the coordinate frame, or do both, and the matrix multiplication depends on which operation is intended.

## Learning objectives

By the end of this lesson, you should be able to:

1. Test linear independence and span.
2. Distinguish a geometric vector from its coordinates in a basis.

## Span, independence, and basis

Given vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ in a vector space, their span is the set of all linear combinations:

$$
\operatorname{span}\{\mathbf{v}_1, \dots, \mathbf{v}_k\} = \left\{ c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k : c_1, \dots, c_k \in \mathbb{R} \right\}.
$$

The vectors are linearly independent when the homogeneous equation

$$
c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k = \mathbf{0}
$$

has only the trivial solution $c_1 = c_2 = \cdots = c_k = 0$. If some nonzero coefficient choice gives $\mathbf{0}$, at least one vector can be built from the others, so the set contains redundancy. A basis is a set that both spans the space and is linearly independent. It provides enough vectors to describe every element in the space with unique coordinates.

In $\mathbb{R}^n$, place candidate basis vectors as columns of a matrix $P = \begin{bmatrix}\mathbf{v}_1 & \cdots & \mathbf{v}_k\end{bmatrix}$. Linear independence is equivalent to $N(P) = \{\mathbf{0}\}$, meaning every column is a pivot column. If $P$ is square ($k = n$), its columns form a basis of $\mathbb{R}^n$ exactly when $P$ is invertible ($\operatorname{rank}(P) = n$, equivalently $\det(P) \ne 0$), which guarantees that its columns are both linearly independent and span $\mathbb{R}^n$. Elimination reveals the pivot count. If a pivot is missing, the columns are dependent and do not span the full space. For a subspace of dimension $k < n$, a basis has $k$ independent vectors that span that subspace; it need not span all of $\mathbb{R}^n$.

## Coordinates are coefficients in a chosen basis

Let $B = (\mathbf{b}_1, \dots, \mathbf{b}_n)$ be an ordered basis of $\mathbb{R}^n$. The coordinate vector $[\mathbf{v}]_B = (c_1, \dots, c_n)^\top$ stores the unique coefficients used to build $\mathbf{v} = \sum_{j=1}^n c_j \mathbf{b}_j$ from those basis vectors. Assembling the basis vectors as columns of the basis matrix

$$
P_B = \begin{bmatrix}\mathbf{b}_1 & \mathbf{b}_2 & \cdots & \mathbf{b}_n\end{bmatrix}
$$

maps basis coordinates to standard coordinates and, via its inverse, maps standard coordinates back to basis coordinates:

$$
[\mathbf{v}]_{\mathrm{standard}} = P_B[\mathbf{v}]_B, \qquad [\mathbf{v}]_B = P_B^{-1}[\mathbf{v}]_{\mathrm{standard}}.
$$

The vector $\mathbf{v}$ itself has not changed; only its numerical description has. The identity matrix $I_n$ is the basis matrix for the standard basis $(\mathbf{e}_1, \dots, \mathbf{e}_n)$, so standard coordinates and the underlying vector are often written with the same numbers. That convenient shorthand can hide a basis change.

## Worked example: one vector, two coordinate lists

Choose $\mathbf{b}_1 = (1, 0)^\top$ and $\mathbf{b}_2 = (1, 1)^\top$. They are linearly independent because the basis matrix with these columns,

$$
P_B = \begin{bmatrix}1 & 1 \\ 0 & 1\end{bmatrix},
$$

has $\det(P_B) = 1 \ne 0$ and two pivots. Suppose the coordinates of $\mathbf{v}$ in this basis are $[\mathbf{v}]_B = (3, 1)^\top$. Then

$$
\mathbf{v} = 3\mathbf{b}_1 + 1\mathbf{b}_2 = 3\begin{bmatrix}1 \\ 0\end{bmatrix} + 1\begin{bmatrix}1 \\ 1\end{bmatrix} = \begin{bmatrix}4 \\ 1\end{bmatrix}.
$$

Thus $[\mathbf{v}]_{\mathrm{standard}} = (4, 1)^\top$, even though $[\mathbf{v}]_B = (3, 1)^\top$. To check the conversion in the other direction, invert $P_B$:

$$
P_B^{-1} = \begin{bmatrix}1 & -1 \\ 0 & 1\end{bmatrix}, \qquad P_B^{-1}\begin{bmatrix}4 \\ 1\end{bmatrix} = \begin{bmatrix}3 \\ 1\end{bmatrix}.
$$

Multiplying the basis matrix by its coordinate vector reconstructs the same vector. If the basis were dependent, the representation would be non-unique; if it did not span the space, some vectors could not be represented at all.

## Change between two bases

Let $P_B$ and $P_C$ have the basis vectors for $B$ and $C$ as columns, both written in standard coordinates. Equating the two reconstructions of the same underlying vector, $P_C[\mathbf{v}]_C = [\mathbf{v}]_{\mathrm{standard}} = P_B[\mathbf{v}]_B$, and left-multiplying by $P_C^{-1}$ yields the change-of-basis map:

$$
[\mathbf{v}]_C = P_C^{-1}P_B[\mathbf{v}]_B = P_{C \leftarrow B}[\mathbf{v}]_B, \qquad P_{C \leftarrow B} = P_C^{-1}P_B.
$$

The rightmost matrix acts first: $P_B$ reconstructs standard coordinates, then $P_C^{-1}$ expresses that same vector in basis $C$. The composite $P_C^{-1}P_B$ is a coordinate conversion, not necessarily a physical movement. Writing a label such as $P_{C \leftarrow B}$ helps keep the direction explicit: it sends coordinates "from $B$ to $C$." Before multiplying, state what frame each vector is expressed in and what frame the result should use.

## Active rotations and passive frame changes

A two-dimensional counterclockwise rotation through angle $\theta$ uses the orthogonal matrix

$$
Q(\theta) = \begin{bmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{bmatrix}, \qquad Q(\theta)^\top Q(\theta) = I_2, \qquad \det Q(\theta) = \cos^2\theta + \sin^2\theta = 1.
$$

For $\theta = 90^\circ$, $Q(90^\circ) = \begin{bmatrix}0 & -1 \\ 1 & 0\end{bmatrix}$. Applying it directly to $\mathbf{v} = (3, 0)^\top$ performs an active rotation, in which the vector moves while the coordinate frame stays fixed. By contrast, a passive frame change keeps the vector fixed and rotates the orthonormal basis counterclockwise by $Q(\theta)$, so the new coordinates use the inverse $Q(\theta)^{-1} = Q(\theta)^\top$:

$$
\mathbf{v}_{\mathrm{active}} = Q(90^\circ)\begin{bmatrix}3 \\ 0\end{bmatrix} = \begin{bmatrix}0 \\ 3\end{bmatrix}, \qquad [\mathbf{v}]_{\mathrm{passive}} = Q(90^\circ)^\top\begin{bmatrix}3 \\ 0\end{bmatrix} = \begin{bmatrix}0 \\ -3\end{bmatrix}.
$$

The sign difference follows from changing the frame rather than rotating the vector.

For any orthonormal basis matrix $Q$, $Q^\top Q = I$, so $Q^{-1} = Q^\top$ and Euclidean lengths and inner products are preserved identically:

$$
(Q\mathbf{u})^\top (Q\mathbf{v}) = \mathbf{u}^\top Q^\top Q\mathbf{v} = \mathbf{u}^\top \mathbf{v}, \qquad \|Q\mathbf{v}\|_2 = \|\mathbf{v}\|_2.
$$

A proper rotation also has $\det Q = +1$; a reflection is orthogonal ($Q^\top Q = I$) but reverses orientation with $\det Q = -1$. General basis matrices need only be invertible: they may stretch, shear, or change orientation. They still convert coordinates, but they do not preserve Euclidean lengths or angles unless they are orthogonal.

## Scaling and numerical care

An algebraically valid basis can still be inconvenient for computation. If one basis vector is thousands of times larger than another, or two vectors are nearly parallel, solving $P_B[\mathbf{v}]_B = [\mathbf{v}]_{\mathrm{standard}}$ for coordinates can amplify roundoff and measurement error. This is a conditioning issue, not a failure of the basis definition: an exactly invertible matrix may be numerically sensitive. Orthonormal bases are often useful because their coordinates preserve lengths and the conversion matrix has a simple inverse $Q^\top$ with condition number $\kappa_2(Q) = 1$. Scaling or orthogonalizing a basis can improve computation, but the coordinate conversion must be applied consistently.

## Common reasoning errors

- Treating a coordinate tuple as the vector itself without stating its basis.
- Multiplying by $P_B$ when the task asks for basis coordinates; that direction requires $P_B^{-1}$.
- Using $Q$ for a passive frame change when the inverse $Q^\top$ is required.
- Assuming every basis change is a rotation or preserves Euclidean lengths.
- Calling a set a basis after checking only linear independence or only span.
- Interpreting a badly scaled basis as mathematically invalid instead of numerically sensitive.

## Further study

MIT OpenCourseWare 18.06SC, *Linear Algebra*, Massachusetts Institute of Technology, offers independent study materials for [Independence, Basis and Dimension](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/ax-b-and-the-four-subspaces/independence-basis-and-dimension/). This is linked for further study; no source text or problem has been reused in this reading.

## Limits of this lesson

The calculations use exact two-dimensional examples. In larger systems, a computed coordinate conversion can be sensitive to roundoff and data error, especially for nearly dependent bases. This lesson defines the transformations; it does not guarantee that a chosen frame or model is appropriate for a physical application.
