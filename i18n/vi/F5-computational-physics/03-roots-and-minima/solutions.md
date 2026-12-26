---
title: Lời giải
source: content/F5-computational-physics/03-roots-and-minima/solutions.md
source_hash: "d13f0298"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rts-ready
1. Số 0,84 nằm trong $[\tfrac12; 1)$, nên khoảng cách là $\tfrac12\epsilon_\mathrm{m} = 2^{-53} = 1{,}11 \times 10^{-16}$.
2. Ở đây $f(1) = -1$ và $f'(1) = 2$, nên tiếp tuyến là $y = -1 + 2(x - 1)$. Nó cắt trục hoành tại $x = 1{,}5$.
3. $\sin E \approx E - E^3/6$.
4. Bốn mươi lần. $2^{-39} = 1{,}8 \times 10^{-12}$ vẫn lớn hơn $10^{-12}$, còn $2^{-40} = 9{,}1 \times 10^{-13}$ thì nhỏ hơn.
:::

::: answer chk:rts-bisection
1. $f(1) = -1$ và $f(2) = 2$. Tại 1,5 có $f = 0{,}25 > 0$, nên khoảng chứa nghiệm trở thành $[1; 1{,}5]$. Tại 1,25 có $f = -0{,}4375$, cho $[1{,}25; 1{,}5]$. Tại 1,375 có $f = -0{,}1094$, cho $[1{,}375; 1{,}5]$. Trung điểm của ba khoảng này cách $\sqrt2$ không quá 0,25; 0,125 và 0,0625. Trung điểm cuối cùng, 1,4375, thực ra cách $\sqrt2$ một khoảng 0,0233.
2. $\log_2 10^6 = 19{,}93$, nên cần 20 lần chia đôi. $\log_2 10^9 = 29{,}90$, nên cần 30 lần.
3. Dấu ở hai đầu khác nhau, nên phương pháp bắt đầu chạy. Các trung điểm dồn về 0, và nó trả về một điểm cách 0 trong phạm vi dung sai, nơi $\lvert 1/x \rvert$ rất lớn. Điểm đó không phải là nghiệm: $1/x$ không liên tục tại 0, nên định lí giá trị trung gian không áp dụng được.
:::

::: answer chk:rts-newton
1. $x_{n+1} = x_n - (x_n^3 - a)/(3x_n^2) = (2x_n + a/x_n^2)/3$. Từ 2, các bước cho 2,1666667 và 2,1545036. Nghiệm là $10^{1/3} = 2{,}1544347$, nên các sai số là 0,0122 và $6{,}9 \times 10^{-5}$.
2. $0{,}5 \times (10^{-4})^2 = 5 \times 10^{-9}$, rồi $0{,}5 \times (5 \times 10^{-9})^2 = 1{,}25 \times 10^{-17}$.
3. $f' = 2(x - 1)$, nên bước Newton cho $x_{n+1} = x_n - (x_n - 1)/2$, và $e_{n+1} = e_n/2$. Định luật @eq:rts-newton-error cần $f'(r) \ne 0$, mà ở đây $f'(1) = 0$.
:::

::: answer chk:rts-secant
1. $x_2 = 2 - 2 \times (2 - 1)/(2 - (-1)) = 4/3 = 1{,}3333$. Nó nhỏ hơn $\sqrt2$ một khoảng 0,0809.
2. $1 \times 10^{-3} \times 10^{-2} = 10^{-5}$, rồi $10^{-5} \times 10^{-3} = 10^{-8}$.
3. `Safe` chỉ nhận điểm dây cung nếu nó nằm hẳn giữa $a$ và $b$, và lấy trung điểm trong trường hợp ngược lại. Sau mỗi điểm mới, nó giữ lại nửa khoảng có đổi dấu. `Secant` lấy giao điểm của đường thẳng với trục hoành ở bất cứ đâu và không giữ khoảng chứa nghiệm nào.
:::

## Phương pháp chia đôi

::: answer exr:rts-predict-check
(a) 42. (b) Bốn bước, từ 1 chữ số lên 2, 4, 8 và 16. (c) Có: $x^3 - 2x + 2$ xuất phát từ 0 nhảy qua lại giữa 0 và 1.
:::

::: solution exr:rts-predict-check
(a) @eq:rts-bisect-steps cho $\lceil \log_2(\pi \times 10^{12}) \rceil = \lceil 41{,}51 \rceil = 42$, cỡ 40. (b) Số chữ số tăng gấp đôi: 2 sau một bước, 4 sau hai bước, 8 sau ba bước và 16 sau bốn bước. Vậy bốn bước cho 15 chữ số. Nghiệm của $x^2 - 2$ xuất phát từ 1 minh họa điều này, với các sai số $10^{-1}$, $10^{-3}$, $10^{-6}$, $10^{-12}$. (c) Có. Với $x^3 - 2x + 2$, bước từ 0 rơi vào 1, và bước từ 1 rơi vào 0. Các điểm xuất phát gần 0 bị kéo vào cùng chu trình đó.
:::

::: answer exr:rts-steps
(a) 21 lần chia đôi, 23 giờ. (b) Khoảng cách là $1{,}16 \times 10^{-10}$; cần 51 lần chia đôi. (c) Khoảng 54 lần chia đôi, và đáp số chỉ đúng tới cỡ một khoảng cách.
:::

::: solution exr:rts-steps
(a) $\log_2(100/(5 \times 10^{-5})) = \log_2(2 \times 10^6) = 20{,}93$, nên cần 21 lần chia đôi. Cộng thêm hai đầu mút là 23 lần tính, tức 23 giờ. Nếu bạn chỉ cần trung điểm cách nghiệm không quá $5 \times 10^{-5}$, thì bớt được một lần chia đôi. Theo @eq:rts-bisect-bound, trung điểm sau 20 lần chia đôi cách nghiệm không quá $100/2^{21} = 4{,}8 \times 10^{-5}$. (b) $2^{19} = 524\,288 \le 10^6 < 2^{20}$, nên khoảng cách là $2^{19 - 52} = 2^{-33} = 1{,}164 \times 10^{-10}$. Dung sai là $4 \times 2^{-52} \times 10^6 = 8{,}88 \times 10^{-10}$. Khi đó $(2 \times 10^6)/(8{,}88 \times 10^{-10}) = 2^{51}$, nên cần 51 lần chia đôi. (c) Một khoảng chứa nghiệm không thể ngắn hơn một khoảng cách, nên không bao giờ đạt được $10^{-12}$. `Bisect` dừng khi giữa hai đầu mút không còn số dấu phẩy động nào, tức sau $\log_2((2 \times 10^6)/(1{,}164 \times 10^{-10})) = 53{,}93$, nghĩa là khoảng 54 lần chia đôi. Như vậy nhiều hơn câu (b) ba lần. Khi đó đáp số chỉ đúng tới cỡ một khoảng cách, $1{,}2 \times 10^{-10}$, chứ không phải $10^{-12}$; dung sai không còn cho biết đáp số tốt đến đâu.
:::

## Phương pháp Newton

::: answer exr:rts-reciprocal
(b) $r_{n+1} = r_n^2$. (c) $0 < x_0 < 2/a$. (d) $r_n = 0{,}1$; 0,01; $10^{-4}$; $10^{-8}$; $10^{-16}$; bước thứ năm cho số dấu phẩy động gần 1/3 nhất.
:::

::: solution exr:rts-reciprocal
(a) $f'(x) = -1/x^2$. Bước Newton là $x_n - (1/x_n - a)/(-1/x_n^2) = x_n + x_n^2(1/x_n - a)$. Biểu thức này bằng $x_n + x_n - a x_n^2 = x_n(2 - a x_n)$. (b) $1 - a x_{n+1} = 1 - 2a x_n + a^2 x_n^2 = (1 - a x_n)^2$. (c) Từ (b) có $r_n = r_0^{2^n}$. Dãy này tiến tới 0 khi và chỉ khi $\lvert r_0 \rvert < 1$, tức là khi $0 < x_0 < 2/a$. Khi đó $x_n = (1 - r_n)/a$ tiến tới $1/a$. Tại $x_0 = 0$ hoặc $2/a$, ta có $r_n = 1$ từ bước đầu tiên trở đi, và $x_n$ đứng yên tại 0. Với các điểm xuất phát khác, $r_n$ tăng không giới hạn và $x_n$ chạy ra $-\infty$. (d) $r_0 = 1 - 0{,}9 = 0{,}1$, rồi $r_n = 0{,}01$; $10^{-4}$; $10^{-8}$ và $10^{-16}$. Sau bốn bước, giá trị chính xác $r_4 = 10^{-16}$ bằng nửa khoảng cách tại 1, và giá trị đã làm tròn $x_4 = 0{,}33333333333333326$ nhỏ hơn số dấu phẩy động gần 1/3 nhất đúng một khoảng cách. Bước thứ năm cho 0,3333333333333333, số dấu phẩy động gần 1/3 nhất, và các bước tiếp theo giữ nguyên nó.
:::

::: answer exr:rts-kepler-july
(a) $293{,}091°$ và $M = -1{,}167784$. (b) $E = -1{,}953568843453$, tức $248{,}069°$; $e_3/e_2^2 = -0{,}2975$ so với $C = -0{,}2985$. (c) $r = 2{,}9200$ au và $\nu = 201{,}99°$. Sao chổi đang tiến lại gần Mặt Trời, còn 224 ngày nữa tới điểm cận nhật.
:::

::: solution exr:rts-kepler-july
(a) $t - t_\mathrm{p} = 2461222{,}5 - 2460240{,}0676 = 982{,}4324$ ngày, nên $M = 2\pi \times 982{,}4324/1206{,}7099 = 5{,}115401$ rad, tức $293{,}091°$. Trừ đi $360°$ được $-66{,}909°$, tức $M = -1{,}167784$ rad. (b) $f(-\pi) = -1{,}974$ và $f(0) = 1{,}168$, nên nghiệm nằm trong $[-\pi; 0]$. Các giá trị đoán và sai số của chúng như sau.

| $n$ | $E_n$ | $e_n$ |
| --- | --- | --- |
| 1 | $-2{,}072985938257$ | $-1{,}194 \times 10^{-1}$ |
| 2 | $-1{,}957407276851$ | $-3{,}838 \times 10^{-3}$ |
| 3 | $-1{,}953573226310$ | $-4{,}383 \times 10^{-6}$ |
| 4 | $-1{,}953568843458$ | $-5{,}733 \times 10^{-12}$ |
| 5 | $-1{,}953568843453$ | 0 |

Tại nghiệm có $\cos E = -0{,}37349$ và $\sin E = -0{,}92763$. Vậy $f' = 1 - e\cos E = 1{,}31638$ và $f'' = e\sin E = -0{,}78578$, cho $C = -0{,}29846$. Tỉ số $e_3/e_2^2 = -4{,}3829 \times 10^{-6}/(3{,}8384 \times 10^{-3})^2 = -0{,}2975$, và $e_4/e_3^2 = -0{,}298$. Nghiệm là $-1{,}953569$ rad, tức $-111{,}931°$ hay $248{,}069°$. (c) $r = 2{,}218212 \times (1 + 0{,}84709 \times 0{,}37349) = 2{,}9200$ au. Tiếp theo, $\tan(E/2) = -1{,}48064$ và $\sqrt{(1 + e)/(1 - e)} = 3{,}47552$, nên $\tan(\nu/2) = -5{,}14601$. Từ đó $\nu/2 = -79{,}003°$ và $\nu = -158{,}006°$, tức $201{,}994°$. Vì $M$ nằm giữa $180°$ và $360°$, sao chổi đã qua điểm viễn nhật và đang rơi về phía Mặt Trời. Lần cận nhật tiếp theo đến vào lúc $t_\mathrm{p} + P$, tức sau $2460240{,}0676 + 1206{,}7099 - 2461222{,}5 = 224{,}28$ ngày, vào ngày 10 tháng 2 năm 2027.
:::

::: answer exr:rts-multiple
(a) $e_{n+1}/e_n \to 1 - 1/m$. (b) Tỉ số tiến tới 0, và $e_{n+1} \approx g'(r)\, e_n^2/(m\, g(r))$. (c) $m$ lẻ: $(x - 1)^3$ đổi dấu tại 1, còn $(x - 1)^2$ thì không.
:::

::: solution exr:rts-multiple
(a) $f'(x) = (x - r)^{m - 1}[m g(x) + (x - r) g'(x)]$. Vậy $f(x_n)/f'(x_n) = e_n g(x_n)/(m g(x_n) + e_n g'(x_n))$. Khi đó bước Newton cho
$$ e_{n+1} = e_n - \frac{e_n g(x_n)}{m g(x_n) + e_n g'(x_n)} = e_n\, \frac{(m - 1) g(x_n) + e_n g'(x_n)}{m g(x_n) + e_n g'(x_n)}. $$
Khi $e_n \to 0$ thì $g(x_n) \to g(r) \ne 0$ và $e_n g'(x_n) \to 0$, nên phân số tiến tới $(m - 1)/m = 1 - 1/m$. Sai số giảm theo một hệ số cố định, nên sự hội tụ là tuyến tính: hệ số 1/2 với $m = 2$ và 2/3 với $m = 3$. (b) Với thừa số $m$,
$$ e_{n+1} = e_n - \frac{m e_n g(x_n)}{m g(x_n) + e_n g'(x_n)} = \frac{e_n^2 g'(x_n)}{m g(x_n) + e_n g'(x_n)}. $$
Vậy $e_{n+1}/e_n \to 0$, và thực ra $e_{n+1} \approx g'(r) e_n^2/(m g(r))$, tức lại là hội tụ bậc hai. Quy tắc này cần biết trước $m$. (c) Gần $r$, $g$ giữ dấu của $g(r)$, nên $f$ đổi dấu tại $r$ khi và chỉ khi $(x - r)^m$ đổi dấu, tức là khi $m$ lẻ. $(x - 1)^3$ bằng $-1$ tại 0 và bằng 1 tại 2, và phương pháp chia đôi tìm được 1. $(x - 1)^2$ dương ở cả hai phía, nên không có khoảng chứa nghiệm nào.
:::

## Phương pháp dây cung

::: answer exr:rts-orders
(a) Dây cung: 1,630 và 1,610. Newton: 2,000. (b) Phương pháp Newton thắng trên mỗi lần tính hàm khi $w < 0{,}440$.
:::

::: solution exr:rts-orders
(a) Với phương pháp dây cung, $\ln(1{,}46 \times 10^{-9}/3{,}97 \times 10^{-6})/\ln(3{,}97 \times 10^{-6}/5{,}08 \times 10^{-4}) = -7{,}908/-4{,}852 = 1{,}630$. Ba sai số tiếp theo cho $-12{,}735/-7{,}908 = 1{,}610$. Cả hai đều gần 1,618. Với phương pháp Newton, $\ln(2{,}276 \times 10^{-14}/1{,}774 \times 10^{-7})/\ln(1{,}774 \times 10^{-7}/4{,}947 \times 10^{-4}) = -15{,}869/-7{,}933 = 2{,}000$. (b) Một bước Newton tốn $1 + w$ lần tính và nâng sai số lên lũy thừa 2. Với $k$ lần tính, nó đi được $k/(1 + w)$ bước, nên sai số được nâng lên lũy thừa $2^{k/(1 + w)} = (2^{1/(1 + w)})^k$. Đó là bậc $2^{1/(1 + w)}$ trên mỗi lần tính hàm. Bậc này vượt 1,618 khi $1/(1 + w) > \ln 1{,}618/\ln 2 = 0{,}6942$, tức là $w < 0{,}440$. Vậy tính đạo hàm phải tốn ít hơn 44 phần trăm so với tính $f$.
:::

::: answer exr:rts-secant-law
(c) $e_{n+1} = \dfrac{f[r, x_n, x_{n-1}]}{f[x_{n-1}, x_n]}\, e_n e_{n-1}$. (d) Tử số tiến tới $f''(r)/2$ và mẫu số tiến tới $f'(r)$.
:::

::: hint exr:rts-secant-law
Ở câu (c), dùng định nghĩa của $f[a, b, c]$ với $a = r$, $b = x_n$ và $c = x_{n-1}$, và để ý rằng $f[a, b] = f[b, a]$. Ở câu (d), đa thức bậc hai $p$ qua ba điểm $(a, f(a))$, $(b, f(b))$ và $(c, f(c))$ có $p'' = 2f[a, b, c]$. Áp dụng định lí Rolle hai lần cho $f - p$, hàm này bằng không tại $a$, $b$ và $c$.
:::

::: solution exr:rts-secant-law
(a) Vì $f(r) = 0$, định nghĩa cho $f[x_n, r] = (f(r) - f(x_n))/(r - x_n) = f(x_n)/(x_n - r)$. Nhân với $e_n = x_n - r$ được $f(x_n) = f[x_n, r]\, e_n$.

(b) Phân số $(x_n - x_{n-1})/(f(x_n) - f(x_{n-1}))$ trong @eq:rts-secant bằng $1/f[x_{n-1}, x_n]$. Vậy bước dây cung là $x_{n+1} = x_n - f(x_n)/f[x_{n-1}, x_n]$. Trừ $r$ ở cả hai vế được $e_{n+1} = e_n - f(x_n)/f[x_{n-1}, x_n]$. Theo (a), số hạng cuối bằng $e_n f[x_n, r]/f[x_{n-1}, x_n]$. Đặt $e_n$ ra ngoài được $e_{n+1} = e_n\,(f[x_{n-1}, x_n] - f[x_n, r])/f[x_{n-1}, x_n]$.

(c) Với $a = r$, $b = x_n$ và $c = x_{n-1}$, định nghĩa trở thành $f[r, x_n, x_{n-1}] = (f[x_n, x_{n-1}] - f[r, x_n])/(x_{n-1} - r)$. Tỉ sai phân hai điểm không phụ thuộc thứ tự các điểm, nên $f[x_n, x_{n-1}] = f[x_{n-1}, x_n]$ và $f[r, x_n] = f[x_n, r]$. Mẫu số $x_{n-1} - r$ chính là $e_{n-1}$. Do đó $f[x_{n-1}, x_n] - f[x_n, r] = f[r, x_n, x_{n-1}]\, e_{n-1}$. Thay vào (b) được định luật của câu (c). Không bước nào dùng phép gần đúng, nên định luật này đúng chính xác.

(d) Gọi $p$ là đa thức bậc hai qua $(a, f(a))$, $(b, f(b))$ và $(c, f(c))$. Viết theo dạng Newton, $p(x) = f(a) + f[a, b](x - a) + f[a, b, c](x - a)(x - b)$. Nó trùng với $f$ tại $a$ và $b$ nhờ hai số hạng đầu, và tại $c$ nhờ định nghĩa của $f[a, b, c]$. Đạo hàm cấp hai của nó là hằng số $2f[a, b, c]$. Hàm $g = f - p$ bằng không tại ba điểm đó. Theo định lí Rolle, $g'$ bằng không tại hai điểm nằm giữa chúng, và $g''$ bằng không tại một điểm $\eta$ nằm giữa hai điểm kia. Vậy $f''(\eta) = p'' = 2f[a, b, c]$. Theo định lí giá trị trung bình, $f[x_{n-1}, x_n] = f'(\zeta)$ với một $\zeta$ nào đó nằm giữa $x_{n-1}$ và $x_n$. Khi $x_{n-1}$ và $x_n$ tiến tới $r$, các điểm $\eta$ và $\zeta$ cũng vậy. Vì $f''$ và $f'$ liên tục, thừa số tiến tới $f''(r)/(2f'(r)) = C$. Điều kiện $f'(r) \ne 0$ giữ cho mẫu số tránh xa 0 khi ở gần nghiệm. Đây chính là @eq:rts-secant-error, với cùng các điều kiện như định luật Newton @eq:rts-newton-error.
:::

::: answer exr:rts-beam
(a) 1,875104; 4,694091; 7,854757 và 10,995541. (c) 6,267.
:::

::: solution exr:rts-beam
(a) $f(0) = 2$, và dấu đổi trong $[1{,}5; 2]$, $[4{,}5; 5]$, $[7{,}5; 8]$ và $[10{,}5; 11]$. `Safe` cho $x_1 = 1{,}875104$, $x_2 = 4{,}694091$, $x_3 = 7{,}854757$ và $x_4 = 10{,}995541$. (b) Viết phương trình dưới dạng $\cos x = -1/\cosh x$. Với $x$ lớn, vế phải tiến tới 0, nên $\cos x$ cũng vậy, và các nghiệm tiến tới các không điểm $(2n - 1)\pi/2$ của $\cos x$. Các giá trị đó là 1,570796; 4,712389; 7,853982 và 10,995574. Các hiệu là 0,3043; $-0{,}0183$; $7{,}8 \times 10^{-4}$ và $-3{,}4 \times 10^{-5}$. Ba hiệu sau giảm mỗi lần khoảng $e^{\pi} = 23$ lần, vì $\cosh x$ tăng theo đúng hệ số đó từ một không điểm của $\cos x$ tới không điểm kế tiếp. (c) $(4{,}694091/1{,}875104)^2 = 6{,}267$, nên mode thứ hai không phải là một họa âm của mode thứ nhất. (d) Giữa hai điểm lấy mẫu, $f$ có thể cắt trục hoành hai lần và kết thúc với đúng dấu lúc đầu. Khi đó phép quét không thấy đổi dấu. Với bước 4, các điểm lấy mẫu 0, 4, 8, 12 cho $f = 2$; $-16{,}8$; $-215{,}9$ và $6{,}9 \times 10^4$. Hai nghiệm 4,694 và 7,855 đều nằm trong $[4; 8]$, và cả hai đều bị bỏ sót. Hãy chọn bước nhỏ hơn khoảng cách nhỏ nhất giữa các nghiệm. Ở đây khoảng cách đó là $4{,}694 - 1{,}875 = 2{,}8$, giữa hai nghiệm đầu tiên; các khoảng cách sau gần bằng $\pi$. Một ước lượng như câu (b) cho biết các khoảng cách này trước khi tìm kiếm.
:::
