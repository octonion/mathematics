# A corner in the equal-population texture boundary

The [resolvent comparison manuscript](https://github.com/lluiseriksson/qst-resolvent-monotones-complete-convertibility) considers quantum states relative to a distinguished pure state. In the two-regime boundary below, $r$ is the source lower-block parameter, $s$ the target parameter and $x$ the source coherence. This November example evaluates the boundary at equal distinguished-state populations.

The paper’s two-regime boundary, with $\Delta=q-p\ge0$, specializes at $\Delta=0$ to

$$
y_{\max}(s)=
\begin{cases}
x\sqrt{s/r},&s\le r,\\[2mm]
x,&s>r.
\end{cases}
$$

The manuscript asserts $C^1$ tangency at the join. But

$$
y_{\max}'(r^-)=\frac{x}{2r},
\qquad
y_{\max}'(r^+)=0.
$$

Since its hypotheses include $x>0$, these derivatives differ. **The $C^1$ assertion needs the additional condition $\Delta>0$.** This follows directly from its displayed formula. 

For a physically admissible example, take

$$
p=q=\frac12,\qquad x=r=\frac14.
$$

Use source lower block $\operatorname{diag}(1/4,1/4)$, target lower block $\operatorname{diag}(s,1/2-s)$, and coherence in the first lower-block coordinate. Near $s=1/4$, the states remain positive, while the boundary becomes

$$
y_{\max}(s)=
\begin{cases}
\sqrt{s}/2,&s\le1/4,\\
1/4,&s>1/4.
\end{cases}
$$

The two derivatives are $1/2$ and $0$.

This corrects a secondary smoothness statement. The boundary formula itself and the main convertibility criterion survive this example.
