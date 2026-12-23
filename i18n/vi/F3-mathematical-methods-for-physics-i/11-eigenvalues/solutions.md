---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/solutions.md
source_hash: "73c8dadb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eig-ready
1. $\mathsf{A}\mathbf{x} = (2 - 1,\ 1 - 2) = (1, -1)$.
2. $(3 - \lambda)(-\lambda) - 4 = \lambda^2 - 3\lambda - 4$.
3. Ma trận chuyển vị có các hàng $(1, 3)$ và $(2, 4)$. Tích vô hướng là $2 - 2 = 0$.
4. $\omega = \sqrt{20/0{,}50} = \qty{6.32}{rad/s}$ và $T = 2\pi/\omega = \qty{0.993}{s}$.
5. $\ddot{x} = -\omega^2 A\cos(\omega t) = -\omega^2 x$, nên $m\ddot{x} = -m\omega^2 x$, bằng $-kx$ khi $\omega^2 = k/m$.
:::

::: answer chk:eig-directions
1. Có. $(8 - 2,\ 2 + 1) = (6, 3) = 3\,(2, 1)$, nên $\lambda = 3$.
2. 5 và $-2$, các phần tử đường chéo, dọc theo các trục. Phép biến đổi kéo giãn tấm cao su 5 lần theo $x$, còn theo $y$ nó lật tấm cao su lại và kéo giãn 2 lần.
3. $\lambda^2 - 7\lambda + 10 = (\lambda - 2)(\lambda - 5) = 0$, nên là 2 và 5.
:::

::: answer chk:eig-two-masses
1. $\mathsf{M}$ có đường chéo 0,50 và \qty{0.50}{kg}. $\mathsf{K}$ có các hàng $(25, -5)$ và $(-5, 25)$ tính bằng \unit{N/m}. Các trị riêng là 20 và \qty{30}{N/m}, nên $\omega = \qty{6.32}{rad/s}$ (\qty{1.01}{Hz}) với $(1, 1)$ và \qty{7.75}{rad/s} (\qty{1.23}{Hz}) với $(1, -1)$.
2. Với một liên kết yếu, $\omega_2 - \omega_1$ tăng tỉ lệ với $k_\mathrm{c}$, nên $T_\mathrm{b}$ giảm xuống khoảng một phần tư, \qty{14}{s}. Giá trị chính xác là \qty{14.6}{s}, vì giờ liên kết không còn yếu như trước.
3. Trong $(1, 1)$, hai quả nặng chuyển động cùng nhau, lò xo giữ nguyên chiều dài và không kéo quả nặng nào, nên mỗi quả dao động như thể không có lò xo.
:::

::: answer chk:eig-symmetric
1. $\lambda = 0 \pm \sqrt{9 + 16} = \pm 5$. Với 5, hàng thứ nhất cho $-2x + 4y = 0$, nên được $(2, 1)$. Với $-5$, nó cho $8x + 4y = 0$, nên được $(1, -2)$. Tích vô hướng là $2 - 2 = 0$.
2. $(4, -3)$, hoặc một bội bất kì của nó.
3. $1 \pm \sqrt{0{,}0225 + 0{,}0025} = 1 \pm 0{,}158$, nên là 1,158 và 0,842, cách nhau 0,316.
:::

::: answer chk:eig-tower
1. $\mathsf{K}/k$ có các hàng $(2, -1)$ và $(-1, 1)$. Vậy $\lambda_1 + \lambda_2 = 3$ và $\lambda_1\lambda_2 = 1$.
2. $\mathsf{K}$ tăng gấp đôi, nên mỗi trị riêng tăng gấp đôi, và mỗi tần số tăng $\sqrt{2} = 1{,}41$ lần. Các dạng mode không đổi.
3. $0{,}445 \times 0{,}802 + 0{,}802 \times (-1) + 1 \times 0{,}445 = 0{,}357 - 0{,}802 + 0{,}445 = 0$.
:::

::: answer chk:eig-molecules
1. Khối tâm dịch chuyển một đoạn $(m_\mathrm{O} \cdot 1 + m_\mathrm{C} \cdot (-2m_\mathrm{O}/m_\mathrm{C}) + m_\mathrm{O} \cdot 1)/M = 0$.
2. Một độ dịch chuyển của cả phân tử không kéo giãn liên kết nào, nên nó không tốn năng lượng. Khi đó mỗi hàng của $\mathsf{K}$ có tổng bằng không, và $\mathsf{K}(1, 1, \dots, 1) = \mathbf{0}$.
3. $\mathbf{L} = \omega(-0{,}0150; 0{,}0300)$ tính bằng \unit{kg m^2}, hợp với $\boldsymbol{\omega}$ một góc $\arctan(0{,}0150/0{,}0300) = 26{,}6^\circ$.
:::

::: answer chk:eig-checks
1. $\lambda_3 = 10 - 1 - 2 = 7$, và $\det = 1 \times 2 \times 7 = 14$.
2. $R = (1, 0)^\mathsf{T}\mathsf{K}(1, 0)/m = 2k/m$, nằm giữa $k/m$ và $3k/m$.
3. Vết: $0{,}198 + 1{,}555 + 3{,}427 = 5{,}18$, không phải 5. (Tích, 1,055, cũng không khớp.)
:::

## Những hướng không bị quay

::: answer exr:eig-shear
(a) $(1 - \lambda)^2 = 0$, nên $\lambda = 1$ là nghiệm kép. (b) Chỉ các bội của $(1, 0)$: một hướng.
:::

::: solution exr:eig-shear
(a) Vết là 2 và định thức là 1, nên @eq:eig-char2 cho $\lambda^2 - 2\lambda + 1 = (\lambda - 1)^2 = 0$.

(b) $\mathsf{S} - \mathsf{I}$ có các hàng $(0; 0{,}5)$ và $(0, 0)$, nên $0{,}5\,v_y = 0$, và mọi vectơ riêng đều có $v_y = 0$. Phương duy nhất không bị đổi là phương của trục $x$.

(c) Phép trượt dời mỗi điểm theo phương ngang một đoạn bằng nửa độ cao của nó và giữ nguyên độ cao. Ngọn của một vectơ có $v_y \ne 0$ dịch ngang mà không lên xuống, nên vectơ bị nghiêng đi. Chỉ các vectơ có $v_y = 0$ là không bị nghiêng. Một ma trận 2 × 2 có trị riêng kép và chỉ một phương vectơ riêng thì không đối xứng. @sec:eig-symmetric chỉ bảo đảm hai phương vuông góc với nhau cho các ma trận đối xứng, mà $\mathsf{S}$ thì không đối xứng.
:::

::: answer exr:eig-rotation-3d
(a) $\mathrm{e}^{\pm i\theta}$. (b) $(1, 1, 1)$. (c) $120^\circ$.
:::

::: solution exr:eig-rotation-3d
(a) $\mathsf{R}_z(\theta)$ giữ trục $z$ ở nguyên chỗ, nên $\mathsf{R}_z(0, 0, 1) = (0, 0, 1)$ và $\lambda = 1$. Hai trị riêng còn lại là của khối 2 × 2 ứng với phép quay trong mặt phẳng $xy$, chính là $\mathsf{R}(\theta)$ của @eq:eig-rotation: $\mathrm{e}^{\pm i\theta}$.

(b) Ma trận đưa $(x, y, z)$ thành $(z, x, y)$. Để kết quả này bằng $(x, y, z)$, ta cần $x = y = z$, nên trục quay nằm dọc theo $(1, 1, 1)$.

(c) Vết là $0 + 0 + 0 = 0 = 1 + 2\cos\theta$, nên $\cos\theta = -\tfrac{1}{2}$ và $\theta = 120^\circ$. Kiểm tra: ba phép quay như vậy đưa mỗi trục trở về chính nó, và $3 \times 120^\circ = 360^\circ$.
:::

## Các vật liên kết

::: answer exr:eig-three-masses
(b) $2 - \sqrt{2}$, 2 và $2 + \sqrt{2}$, với các dạng mode $(1, \sqrt{2}, 1)$, $(1, 0, -1)$ và $(1, -\sqrt{2}, 1)$. (c) $0{,}765$, $1{,}414$ và $1{,}848$ lần $\sqrt{k/m}$.
:::

::: solution exr:eig-three-masses
(a) $\mathsf{K} = k$ nhân với ma trận có các hàng $(2, -1, 0)$, $(-1, 2, -1)$ và $(0, -1, 2)$. Khai triển theo hàng thứ nhất:
$$ (2 - \lambda)\big[(2 - \lambda)^2 - 1\big] + 1 \times \big[-(2 - \lambda)\big] = (2 - \lambda)\big[(2 - \lambda)^2 - 2\big] . $$
(b) Thừa số thứ nhất cho $\lambda = 2$, và thừa số thứ hai cho $2 - \lambda = \pm\sqrt{2}$. Với $\lambda = 2 - \sqrt{2}$, hàng thứ nhất cho $\sqrt{2}\,x_1 = x_2$, và tính đối xứng cho $x_3 = x_1$: $(1, \sqrt{2}, 1)$. Với $\lambda = 2$, hàng thứ nhất cho $x_2 = 0$: $(1, 0, -1)$. Với $\lambda = 2 + \sqrt{2}$: $(1, -\sqrt{2}, 1)$.

(c) $\omega = \sqrt{\lambda k/m}$: $\sqrt{0{,}586} = 0{,}765$, $\sqrt{2} = 1{,}414$ và $\sqrt{3{,}414} = 1{,}848$. Vết là 6, và $0{,}586 + 2 + 3{,}414 = 6$. Định thức là $2(4 - 1) - 2 = 4$, và $(2 - \sqrt{2})(2 + \sqrt{2}) \times 2 = 2 \times 2 = 4$.

(d) Trong mode $(1, 0, -1)$. Hai vật ở hai đầu dịch chuyển ngược chiều nhau những đoạn bằng nhau. Vì thế hai lò xo nối với vật ở giữa cùng bị kéo giãn hoặc cùng bị nén một lượng như nhau, và hai lực của chúng lên vật này triệt tiêu nhau.
:::

::: answer exr:eig-unequal-carts
(a) $2u^2 - 6u + 3 = 0$, $u = 0{,}634$ và 2,366, nên \qty{5.04}{rad/s} (\qty{0.80}{Hz}) và \qty{9.73}{rad/s} (\qty{1.55}{Hz}). (b) $(1; 1{,}366)$ và $(1; -0{,}366)$, không vuông góc với nhau.
:::

::: solution exr:eig-unequal-carts
(a) $\mathsf{K} - \omega^2\mathsf{M}$ có các hàng $(2k - m\omega^2,\ -k)$ và $(-k,\ 2k - 2m\omega^2)$. Định thức của nó chia cho $k^2$ là $(2 - u)(2 - 2u) - 1 = 2u^2 - 6u + 3$. Các nghiệm là $u = (3 \mp \sqrt{3})/2 = 0{,}634$ và 2,366. Với $k/m = \qty{40}{s^-2}$, $\omega = \sqrt{40u}$ cho \qty{5.04}{rad/s} và \qty{9.73}{rad/s}.

(b) Hàng thứ nhất cho $x_2 = (2 - u)\,x_1$: $(1; 1{,}366)$ và $(1; -0{,}366)$. Trong mode chậm, xe nặng dịch chuyển nhiều hơn. Tích vô hướng là $1 - 0{,}500 = 0{,}500$, khác không: các dạng mode không vuông góc với nhau.

(c) $\mathbf{a}_1^\mathsf{T}\mathsf{M}\,\mathbf{a}_2 = m \times 1 \times 1 + 2m \times 1{,}366 \times (-0{,}366) = m(1 - 1{,}000) = 0$. Chính xác thì $1{,}366 \times 0{,}366 = (\sqrt{3} + 1)(\sqrt{3} - 1)/4 = \tfrac{1}{2}$.
:::

::: answer exr:eig-two-floor
(a) $0{,}382$ và $2{,}618$. (b) \qty{6.22}{Hz} và \qty{16.29}{Hz}. (c) $(1; 1{,}618)$ và $(1; -0{,}618)$. Các tầng chuyển động ngược chiều nhau trong mode nhanh.
:::

::: solution exr:eig-two-floor
(a) $\mathsf{K}/k$ có các hàng $(2, -1)$ và $(-1, 1)$, với vết 3 và định thức 1. Vậy $\lambda^2 - 3\lambda + 1 = 0$ và $\lambda = (3 \mp \sqrt{5})/2 = 0{,}382$ và 2,618.

(b) Tỉ lệ vàng thỏa mãn $\varphi^2 = \varphi + 1 = 2{,}618$, và $1/\varphi^2 = 0{,}382$. Vậy $\sqrt{\lambda} = 1/\varphi$ và $\varphi$. Với $\sqrt{k/m} = \qty{63.25}{rad/s}$, các tần số là $63{,}25/(1{,}618 \times 2\pi) = \qty{6.22}{Hz}$ và $63{,}25 \times 1{,}618/2\pi = \qty{16.29}{Hz}$.

(c) Hàng thứ nhất cho $x_2 = (2 - \lambda)\,x_1$: $(1; 1{,}618)$ và $(1; -0{,}618)$. Trong mode thứ hai, mode nhanh, các tầng chuyển động ngược chiều nhau.
:::

::: answer exr:eig-beat-design
(a) \qty{0.34}{N/m}. (b) $\delta = 0{,}0047$ và $c = 0{,}065$: sự trao đổi gần như trọn vẹn, \qty{99.5}{\%}. (c) Khoảng \qty{16}{cm}.
:::

::: solution exr:eig-beat-design
(a) $\omega_1 = \sqrt{9{,}81/1{,}00} = \qty{3.132}{rad/s}$ và $\omega_2 - \omega_1 = 2\pi/30 = \qty{0.209}{rad/s}$, nên $\omega_2 = \qty{3.342}{rad/s}$. Theo @eq:eig-pendulums, $2k_\mathrm{c}/m = \omega_2^2 - \omega_1^2 = \qty{1.356}{s^-2}$, nên $k_\mathrm{c} = \qty{0.339}{N/m}$.

(b) Các phần tử đường chéo của $\mathsf{K}/m$ là $g/L + k_\mathrm{c}/m$: 10,488 và \qty{10.391}{s^-2}, với trung bình $\omega_0^2 = \qty{10.44}{s^-2}$. Vậy $\delta = 0{,}0485/10{,}44 = 0{,}0047$ và $c = 0{,}678/10{,}44 = 0{,}065$. Vì $\delta$ nhỏ hơn $c$ mười bốn lần, các mode vẫn rất gần $(1, 1)$ và $(1, -1)$, và phần năng lượng truyền sang là $c^2/(c^2 + \delta^2) = 0{,}995$.

(c) Một nửa năng lượng truyền sang khi $\delta = c$. Một hiệu chiều dài $\Delta L$ làm $g/L$ thay đổi khoảng $g\,\Delta L/L^2$, nên $\delta \approx g\,\Delta L/(2\omega_0^2L^2) = 0{,}47\,\Delta L$ với $\Delta L$ tính bằng mét, và $\delta = 0{,}065$ cần $\Delta L \approx \qty{0.14}{m}$. Nếu giải không dùng phép gần đúng thì $\Delta L = \qty{0.16}{m}$. Một sợi dây dài thừa hơn khoảng \qty{15}{cm} sẽ làm hỏng thí nghiệm biểu diễn.
:::

## Phân tử và vật rắn

::: answer exr:eig-co2-isotope
(a) \qty{2282}{cm^-1}, thấp hơn \qty{0.1}{\%} so với giá trị đo \qty{2284.5}{cm^-1}. (b) \qty{1333}{cm^-1}, không dịch chuyển.
:::

::: solution exr:eig-co2-isotope
(a) Các lò xo giữ nguyên, nên $\tilde\nu_\mathrm{a}$ tỉ lệ với $\sqrt{1/m_\mathrm{O} + 2/m_\mathrm{C}}$:
$$ \tilde\nu_\mathrm{a}' = \qty{2349}{cm^-1}\times\sqrt{\frac{1/15.995 + 2/13.003}{1/15.995 + 2/12.000}} = \qty{2349}{cm^-1} \times 0.9715 = \qty{2282}{cm^-1} . $$
Dải phổ đo được nằm tại \qty{2284.5}{cm^-1}, cao hơn \qty{2.5}{cm^-1}, tức \qty{0.1}{\%}. Mô hình dự đoán độ dịch \qty{67}{cm^-1}, còn độ dịch đo được là \qty{64.5}{cm^-1}.

(b) Trong dao động co giãn đối xứng, nguyên tử cacbon không chuyển động, nên khối lượng của nó không có mặt trong kết quả: $\omega_\mathrm{s}^2 = (k + 2k')/m_\mathrm{O}$, và mô hình lại cho \qty{1333}{cm^-1}.

(c) Độ dịch được dự đoán đúng trong khoảng \qty{4}{\%} độ lớn của nó, mà không cần khớp thêm số nào. Vậy các lò xo, do các electron quyết định, là như nhau với cả hai loại cacbon, đúng như mô hình giả thiết.
:::

::: answer exr:eig-plate-square
(b) \qty{0.00333}{kg m^2} đối với đường chéo và \qty{0.0233}{kg m^2} đối với đường thẳng vuông góc với nó.
:::

::: solution exr:eig-plate-square
(a) Với $a = \qty{0.20}{m}$, $\int x^2\,\mathrm{d}m = \int y^2\,\mathrm{d}m = Ma^2/3 = \qty{0.01333}{kg m^2}$ và $\int xy\,\mathrm{d}m = Ma^2/4 = \qty{0.0100}{kg m^2}$. Vậy $\mathsf{I}$ có các hàng $(0{,}01333; -0{,}0100)$ và $(-0{,}0100; 0{,}01333)$.

(b) Ma trận này có dạng của ma trận các xe: $\lambda = 0{,}01333 \mp 0{,}0100$, tức là \qty{0.00333}{kg m^2} dọc theo $(1, 1)$, đường chéo, và \qty{0.0233}{kg m^2} dọc theo $(1, -1)$.

(c) Đường chéo đi qua tâm và nằm trong mặt phẳng, nên mômen đối với nó là $Ma^2/12 = 0{,}04/12 = \qty{0.00333}{kg m^2}$, đúng như đã tìm được.
:::

## Tính toán

::: answer exr:eig-go-tower
(a) 4,48; 12,55 và \qty{18.14}{Hz}. (b) $f_2/f_1 = 2{,}98$ và $f_3/f_1 = 4{,}89$.
:::

::: solution exr:eig-go-tower
Hàm `Jacobi` của `examples/F3/towermodes` quét qua các phần tử ngoài đường chéo. Với mỗi phần tử $b_{pq}$, nó quay mặt phẳng của các trục $p$ và $q$ một góc sao cho phần tử đó bằng không, theo bước dưới đây. Nó dừng khi mọi phần tử ngoài đường chéo đều nhỏ hơn $10^{-14}$ lần phần tử lớn nhất. Một phép quay làm hỏng các số không đã tạo ra trước đó, nhưng mỗi lượt quét làm chúng nhỏ đi, và vài lượt quét là đủ: bốn lượt với tòa tháp ba tầng, sáu lượt với tòa tháp mười tầng. Các cột của `v` tích lũy các phép quay, nên cuối cùng chúng trở thành các dạng mode.

```go file=examples/F3/towermodes/towermodes.go region=rotate
// The angle that sets b[p][q] to zero: tan 2t = 2 b_pq / (b_qq - b_pp).
t := 0.5 * math.Atan2(2*b[p][q], b[q][q]-b[p][p])
c, s := math.Cos(t), math.Sin(t)
for k := 0; k < n; k++ { // the columns p and q
    bp, bq := b[k][p], b[k][q]
    b[k][p], b[k][q] = c*bp-s*bq, s*bp+c*bq
}
for k := 0; k < n; k++ { // the rows p and q
    bp, bq := b[p][k], b[q][k]
    b[p][k], b[q][k] = c*bp-s*bq, s*bp+c*bq
}
for k := 0; k < n; k++ {
    vp, vq := v[k][p], v[k][q]
    v[k][p], v[k][q] = c*vp-s*vq, s*vp+c*vq
}
```

(a) Chương trình cho các trị riêng 0,198; 1,555 và 3,247 của @ex:eig-tower, và các tần số 4,48; 12,55 và \qty{18.14}{Hz}.

(b) Với mười tầng, ba tần số thấp nhất là 1,50; 4,48 và \qty{7.35}{Hz}, nên $f_2/f_1 = 2{,}98$ và $f_3/f_1 = 4{,}89$.

(c) Các tỉ số của tòa tháp mười tầng gần với $3$ và $5$. Một bức tường biến dạng do cắt là giới hạn của một tòa tháp có rất nhiều tầng mỏng. Các mode thấp nhất của một tòa tháp nhiều tầng biến đổi chậm từ tầng này sang tầng khác, nên chúng không nhận ra rằng khối lượng tập trung thành từng khối riêng. Với ba tầng, mode thứ hai và mode thứ ba thay đổi nhiều từ tầng này sang tầng kế tiếp. Khi đó việc khối lượng tập trung thành khối trở nên quan trọng, và các tỉ số giảm xuống 2,80 và 4,05.
:::

## Thực hành tòa tháp

::: answer exr:eig-lab-predict
(a) \qty{4.480(56)}{Hz}, \qty{12.55(16)}{Hz} và \qty{18.14(23)}{Hz}. (b) $-1{,}1$, $-1{,}2$ và $-1{,}4$ lần độ bất định. (c) \qty{205.4}{g}, nhiều hơn khoảng \qty{5}{g}, gần với \qty{6.0}{g} trung bình của các cột.
:::

::: solution exr:eig-lab-predict
(a) Với $k = \qty{800}{N/m}$ và $m = \qty{0.200}{kg}$, @ex:eig-tower cho 4,480; 12,552 và \qty{18.138}{Hz}. Mỗi $f$ tỉ lệ với $\sqrt{k}$, nên một sai số \qty{2.5}{\%} của $k$, chung cho tất cả, cho \qty{1.25}{\%} trên mỗi tần số: \qty{4.480(56)}{Hz}, \qty{12.55(16)}{Hz} và \qty{18.14(23)}{Hz}. (b) Các khoảng chênh là $-0{,}060$, $-0{,}182$ và \qty{-0.318}{Hz}, tức $-1{,}1$, $-1{,}2$ và $-1{,}4$ lần độ bất định: mỗi giá trị đều khớp, dù cả ba đều thấp. (c) $f$ tỉ lệ với $1/\sqrt{m}$, nên $m = \qty{200}{g} \times (4{,}480/4{,}42)^2 = \qty{205.4}{g}$, nhiều hơn khoảng \qty{5}{g} trên mỗi tầng. Các cột thêm 7,2; 7,2 và \qty{3.6}{g} vào ba tầng, trung bình \qty{6.0}{g}, đủ để giải thích khoảng chênh.
:::

::: answer exr:eig-lab-ratios
(b) Mỗi $k$ nhỏ hơn \qty{2}{\%}, các tần số thấp hơn \qty{1}{\%}, các tỉ số không đổi. (c) Tầng cột 1: 2,779 và 3,970; tầng cột 2: 2,771 và 4,092; tầng cột 3: 2,858 và 4,102; có.
:::

::: solution exr:eig-lab-ratios
(a) $\mathsf{K}$ trở thành $s\mathsf{K}$ và $\mathsf{M}$ trở thành $\mu\mathsf{M}$, nên $s\mathsf{K}\mathbf{a} = \omega'^2\mu\mathsf{M}\mathbf{a}$ đúng với các dạng mode cũ, với $\omega'^2 = (s/\mu)\,\omega^2$. Mọi tần số được nhân với $\sqrt{s/\mu}$, và hệ số này bị triệt tiêu trong một tỉ số. (b) Các độ dịch chuyển tầng cột lớn hơn \qty{2}{\%}, nên mỗi $k = F/d$ nhỏ hơn \qty{2}{\%}, $s = 0{,}98$. Các tần số của mô hình giảm \qty{1}{\%}, khoảng $\sqrt{0{,}98} = 0{,}990$; các tỉ số không đổi. (c) Chương trình cho:

| Tầng cột cứng | $f_1$ (Hz) | $f_2/f_1$ | $f_3/f_1$ |
| --- | --- | --- | --- |
| không có | 4,480 | 2,802 | 4,049 |
| 1 | 4,594 | 2,779 | 3,970 |
| 2 | 4,552 | 2,771 | 4,092 |
| 3 | 4,502 | 2,858 | 4,102 |

Mỗi lựa chọn làm các tỉ số dịch đi từ 0,8 đến \qty{2.0}{\%}, mỗi lựa chọn theo một kiểu riêng, nên các tỉ số đo tới \qty{0.1}{\%} phân biệt được ba trường hợp. Một chân tháp cứng làm giảm cả hai tỉ số; một đỉnh tháp cứng làm tăng cả hai.
:::

::: answer exr:eig-lab-shape
(a) $(0{,}439; 0{,}802; 1)$ và $(0{,}775; 1; 0{,}463)$. (b) Từ pha của mỗi tầng tại đỉnh của mode 3. (c) Cửa sổ nhân mọi tầng với cùng một hệ số.
:::

::: solution exr:eig-lab-shape
(a) Mode 1: $(765{,}2; 1396{,}6; 1742{,}3)/1742{,}3 = (0{,}439; 0{,}802; 1)$, so với $(0{,}445; 0{,}802; 1)$. Mode 3: $(50{,}5; 65{,}2; 30{,}2)/65{,}2 = (0{,}775; 1; 0{,}463)$, so với $(0{,}802; 1; 0{,}445)$ cho độ lớn các thành phần của $\mathbf{a}_3$. Các dạng mode khớp nhau tới khoảng 0,03; mode 3 kém chắc chắn hơn, vì các đỉnh của nó nhỏ, từ 30 đến \qty{65}{\mu m}, và nhiễu làm chúng dịch nhiều hơn. (b) So sánh các tầng theo thời gian. Lọc mỗi bản ghi trong một dải hẹp quanh đỉnh của mode 3, hoặc lấy pha của phép biến đổi Fourier tại đỉnh đó trên mỗi tầng. Các tầng chuyển động cùng chiều có pha bằng nhau, còn các tầng chuyển động ngược chiều lệch pha nhau nửa vòng. Tầng giữa chuyển động ngược với các tầng 1 và 3, nên $\mathbf{a}_3 = (0{,}802; -1; 0{,}445)$, sai khác một dấu. (c) Cửa sổ nhân bản ghi của mọi tầng với cùng một hàm của thời gian. Trong một mode, chuyển động của mọi tầng phụ thuộc thời gian theo cùng một hàm, nên cửa sổ làm thấp đỉnh của mode đó ở mọi tầng theo cùng một hệ số. Hệ số này triệt tiêu khi dạng mode được chia tỉ lệ.
:::
