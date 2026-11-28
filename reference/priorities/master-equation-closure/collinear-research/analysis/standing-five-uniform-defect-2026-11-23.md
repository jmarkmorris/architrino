# An independent all-phase acceleration check of the standing five-member waveform

The [represented periodic path](../../../../../scripts/braid-program/smooth_surface_flight_20261123/standing_five_waveform.json) has two independent positive coordinates, their negatives, and a fixed middle member. The [direct Arb instrument](../../../../../scripts/eom/smooth-standing-uniform-defect.py) bounds the acceleration required by this path minus the sum of every causal reception under the [selected smooth short-range equation](../../equation-variants/smooth-short-range/definition.md). Its maximum absolute value over the entire real period is below $2.234\times10^{-12}$ for the inner positive coordinate and $2.254\times10^{-13}$ for the outer coordinate. Reflection gives the same bounds on the left, and the middle acceleration cancels identically. These are defects of the supplied trigonometric polynomial. Establishing the existence of a nearby exact periodic solution also requires an inverse bound and control of nonlinear perturbations.

## Real receptions

Write phase as $\theta$, angular frequency as $\omega$, and the supplied positions as $X_i(\theta)$. Interpret both the coefficients and frequency as the binary64 values returned by the JSON reader. At each of 4,096 evenly spaced phases the signed age equation is $d=n[X_i(\theta)-X_j(\theta-\omega d)]$, where $n$ is the sign of the current receiver position minus the source position. The maximum physical speed $q<1$ makes its residual strictly increasing, with slope at least $1-q$. Each ordered pair of distinct members has exactly one positive solution. There are no positive self ages. The instrument bounds every adjacent gap below across the entire period by subtracting the two-body displacement bound from the grid minimum. It gives a lower bound of 0.03752.

A floating-point Newton iterate provides a trial age. At that trial point 144-bit Arb arithmetic encloses the residual $e$ and hence the true age within $|e|/(1-q)$. Unlike substitution of an approximate age alone, this also allows for the change in emitter velocity using the global upper bound on acceleration. Interval evaluation of the four signed responses and the required second derivative then gives the defect at each grid node. Real harmonics, their differentiated values and discrete reconstruction on a known single sinusoid passed before measuring the target.

## Control between nodes

Take $\sigma=1/16$ and $\delta=0.08$. For $|\theta-\theta_0|\le\sigma$ about a real phase and $|d-d_0|\le\delta$ about its true real age, the source has imaginary phase below $0.15$. If $P$ bounds $|X'_i|$ in that larger strip, the computed inequalities are $\omega P<0.377079$ and $2P\sigma+\omega P\delta<\delta$. Therefore the signed age map is a uniform complex contraction into the age disk. Its fixed point is analytic, and uniqueness on the real axis joins these extensions over the phase strip. Since $|\operatorname{Im} d|\le\delta$, $|1+d^2|\ge (1-\delta)^2$. The ordinary real positive square root extends there without ambiguity. Direct bounds on the four responses and $X_i''$ give $|R_i|\le15.102$ for the analytic acceleration defect.

On a uniform grid of $N=4096$ nodes and $m=N/4$, discrete reconstruction with twice the Fejér kernel of order $2m$ minus the Fejér kernel of order $m$ reproduces polynomials through degree $m$. The discrete kernel has sup operator norm at most three since both Fejér kernels are nonnegative and their discrete averages are one. Fourier coefficients of an analytic strip function bounded by $M$ satisfy $|\widehat R_k|\le M e^{-\sigma |k|}$. The sup norm of the omitted harmonics is therefore at most $2M e^{-\sigma(m+1)}/(1-e^{-\sigma})$. Applying the uniform and discrete bounds to that same tail gives

$$
\|R_i\|_\infty\le 3\max_j|R_i(2\pi j/N)|+
\frac{8M e^{-\sigma(m+1)}}{1-e^{-\sigma}}.
$$

The last term is below $3.005\times10^{-25}$. A different root count, a phase at which the reported residual exceeds its stated bound, or a failure of either contraction inequality would invalidate this check. The [independent EOM solver comparison on reconstructed cubics](../../../../../scripts/eom/smooth-periodic-ensemble-check.py) can also inspect individual causal rows at supplied phases.
