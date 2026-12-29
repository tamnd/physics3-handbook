---
title: Notes
---

## History

::: note {for=history}
Elimination is about two thousand years old. The Chinese *Nine Chapters on the Mathematical Art* solve systems of several unknowns with counting rods on a board. They use the column operations we still use. In Europe the rule entered the textbooks from Newton's notes on algebra. Gauss used it for his least squares fits of orbits, and his name stuck to it only in the twentieth century. Grcar tells the whole story [@grcar2011].
:::

::: note {for=history}
The first electronic computers raised a fear: would the rounding of millions of operations swamp the answer? One estimate of 1943 said that the errors could grow four times with each unknown [@higham2002]. In 1947 John von Neumann and Herman Goldstine analysed the rounding errors of the process in full [@vonneumann1947]. For symmetric positive definite matrices they bounded the errors, and showed that these grow far more slowly than the pessimists feared. Their paper is often taken as the start of modern numerical analysis.
:::

::: note {for=history}
Alan Turing wrote elimination as the product of a lower and an upper triangular matrix in 1948 [@turing1948]. In the same paper he gave the name *condition number* to the factor by which a matrix can magnify the errors of its data. James Wilkinson, who had worked with Turing on the ACE computer, turned the question round in 1961 [@wilkinson1961]. He did not ask how wrong the computed answer is, but which nearby problem it solves exactly. This backward view explained why elimination with partial pivoting works so well, and the growth bound $2^{N-1}$ came from the same paper.
:::

::: note {for=history}
Hilbert met his matrix in 1894, when he fitted polynomials on an interval by least squares [@hilbert1894]. He computed its determinant, which is tiny. The matrix later became the standard test of an ill-conditioned system, because its condition number grows so fast and its exact inverse is known.
:::

::: note {for=history}
Fits by least squares were made with the normal equations for a century and a half after Gauss and Legendre. Läuchli showed in 1961 how they can fail on a matrix that is not ill-conditioned at all [@lauchli1961]. Householder had given the reflections in 1958, to bring a matrix to triangular form without ever squaring it [@householder1958]. Golub put the two together in 1965 [@golub1965]. He worked out in detail how to fit by Householder's QR. The analysis of its rounding errors followed in the next few years. Library routines for least squares have worked that way ever since.
:::

::: note {for=history}
Richard von Mises and Hilda Pollaczek-Geiringer described the power method in 1929, in a paper on practical ways to solve equations [@vonmises1929]. Jacobi's rotations are more than 80 years older. Jacobi used them in 1846 for the slow changes of the orbits of the planets, and he turned his matrix by hand [@jacobi1846]. The method was taken up again on the first electronic computers. It is short to program, and every step is a rotation, which keeps the rounding small.
:::

::: note {for=teachers}
The carbon line of @sec:lin-eigen is more than a test of a model. The strength of the line near 607 per centimetre is the standard way to measure how much carbon a wafer of silicon holds. Newman and Willis already used it that way [@newman1965]. A class can compare the local mode of the chain with the measured line. Then it can ask what the 5 percent left over says about the springs.
:::

::: note {for=teachers}
Grid operators use the DC model every day, because it is linear and fast. They correct it for the losses and check its flows with the full AC equations when it matters. Stott, Jardim and Alsaç compare the two and list what the DC model leaves out [@stott2009]. MATPOWER, from which the 14-bus case comes, solves both [@zimmerman2011].
:::

## Where it goes

Chapter 9 turns the eigenvalue problem of a differential equation into one of a tridiagonal matrix. It finds the levels of a quantum well with the ideas of @sec:lin-eigen. Chapter 11 on partial differential equations uses the tridiagonal solver of @sec:lin-lu at every step of the Crank-Nicolson method. Volume F2 gives the statistics of a fit by least squares, and volume F3 the algebra of matrices and the singular values behind @eq:mtx-condition.

## Other books

Trefethen and Bau [@trefethen1997] teach the subject in short lectures, with conditioning and stability in Part III and the solution of systems in Part IV. Golub and Van Loan [@golub2013] is the reference for the algorithms, with sparse and banded systems. Higham [@higham2002] derives the error bounds with care and gives the history of each. Newman [@newman2013] treats elimination, LU and tridiagonal systems in his Chapter 6, with programs in Python. Golub and Van Loan treat least squares by QR in their Chapter 5 and symmetric eigenvalue problems, with the Jacobi method, in their Chapter 8.
