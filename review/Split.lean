import Std
open Std Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000
variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R]
  [IsLinearOrder R] [OrderedRing R]

theorem splitGap (p c x y s h : R)
    (hc : 1 < c) (hx : -1 ≤ p*x) (hy : x^2+y^2=1)
    (hs : s^2=(2*c^2-1)^2-1) (hh : 0 < h) :
    let f := 2*(p+(2*c^2-1)*x)
    let g := 2*s*y
    let D := 2*(p+x)
    0 < 4*h^2*(c^2*(f^2+g^2)+D*(x*f-y*g)) := by
  let f := 2*(p+(2*c^2-1)*x)
  let g := 2*s*y
  let D := 2*(p+x)
  change 0 < 4*h^2*(c^2*(f^2+g^2)+D*(x*f-y*g))
  have hc2 : 0 < c^2-1 := by
    have H := mul_pos (show 0 < c-1 by grind) (show 0 < c+1 by grind)
    grind
  have H := mul_pos hc2 (show 0 < c^2+p*x by grind)
  have E : f^2+g^2-D^2=16*(c^2-1)*(c^2+p*x) := by
    unfold f g D
    grind
  have N : 0 < f^2+g^2 := by
    have H0 := sq_nonneg (a:=D)
    grind
  have Z := mul_pos hc2 N
  have U := sq_nonneg (a:=f+D*x)
  have V := sq_nonneg (a:=g-D*y)
  have I : 2*(c^2*(f^2+g^2)+D*(x*f-y*g)) =
      2*((c^2-1)*(f^2+g^2))+(f^2+g^2-D^2)+(f+D*x)^2+(g-D*y)^2 := by
    grind
  apply mul_pos
  · have H2 := mul_pos hh hh
    grind
  · grind
#print axioms splitGap

theorem dotBound {q : R} (hq : 0 ≤ q) (z w : R) (e : z^2+w^2=q^2) : 0 ≤ z+q := by
  apply Classical.byContradiction
  intro h
  have H0 := mul_pos (show 0 < -(z+q) by grind) (show 0 < q-z by grind)
  have h0 := sq_nonneg (a:=w)
  have id : -(z+q)*(q-z) = z^2-q^2 := by grind
  rw [id, ← e] at H0
  grind

theorem threeRows (r s p x m n u v f g A B : R)
    (hrs : s < r) (hs : 1 ≤ s) (hx : -1 ≤ p*x)
    (hm : 0 ≤ m) (hn : 0 ≤ n)
    (h1 : m^2 = 4*((p+r*x)^2+(r^2-1)*(1-x^2)))
    (h2 : n^2 = 4*((p+s*x)^2+(s^2-1)*(1-x^2)))
    (hz : u^2+v^2 = m^2) (hw : f^2+g^2 = n^2)
    (ha : 0 ≤ A) (hb : 0 ≤ B) (hab : A+B=r*s-1) :
    0 < (r^2-1)*m^2+(s^2-1)*n^2+2*A*(u*f-v*g)+2*B*(u*f+v*g) := by
  have H := mul_pos (show 0 < r-s by grind) (show 0 < r+s+2*(p*x) by grind)
  have diff : 0 < m^2-n^2 := by grind
  have lt : 0 < m-n := by
    apply Classical.byContradiction; intro h
    have h0 := mul_nonneg (show 0 ≤ n-m by grind) (show 0 ≤ n+m by grind)
    grind
  have P := mul_nonneg (show 0 ≤ r-s by grind) hn
  have L := mul_pos (show 0 < r-1 by grind) lt
  have W := mul_pos (show 0 < r+1 by grind) lt
  have base := mul_pos (show 0 < r*m-s*n-(m-n) by grind)
                       (show 0 < r*m-s*n+(m-n) by grind)
  have mn := mul_nonneg hm hn
  have a := mul_nonneg ha (dotBound mn (u*f-v*g) (u*g+v*f) (by grind))
  have b := mul_nonneg hb (dotBound mn (u*f+v*g) (u*g-v*f) (by grind))
  have e : (A+B)*(m*n)=(r*s-1)*(m*n) := by rw [hab]
  grind
#print axioms threeRows
