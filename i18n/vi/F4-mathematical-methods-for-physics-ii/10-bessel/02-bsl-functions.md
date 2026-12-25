---
title: Các hàm Bessel
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/02-bsl-functions.md
source_hash: "32dd041f"
translator: agent
reviewed_by: ""
---

Chương 8 đã tìm các mode của sợi xích treo dưới dạng một chuỗi lũy thừa, và tìm các không điểm của chúng bằng cách cộng chuỗi. Phương trình Bessel cũng chịu thua công cụ ấy. Một chuỗi cho một nghiệm hữu hạn ở tâm, còn nghiệm thứ hai tiến ra vô cùng ở đó. Mục này dựng hai nghiệm ấy, rồi hỏi chúng làm gì ở xa tâm. Đó là nơi trống và thấu kính cần đến các không điểm.

## Một chuỗi hữu hạn ở tâm

Thử trong @eq:bsl-bessel một chuỗi lũy thừa bắt đầu bằng một lũy thừa $x^s$ nào đó, $y = \sum_m a_m x^{m+s}$. Các số hạng $x^2y'' + xy' - n^2y$ cho $\sum a_m\bigl((m + s)^2 - n^2\bigr)x^{m+s}$, còn số hạng $x^2y$ nâng mọi lũy thừa lên hai bậc. Lũy thừa thấp nhất, $x^s$, chỉ xuất hiện một lần, nên $a_0(s^2 - n^2) = 0$. Vậy $s = n$ hoặc $s = -n$. Chọn $s = n$, nghiệm hữu hạn ở tâm. Khi đó lũy thừa $x^{m+n}$ cho $a_m\,m(m + 2n) = -a_{m-2}$. Mọi số hạng lẻ đều bằng không, và mỗi số hạng chẵn bằng $-(x/2)^2/\bigl(j(j + n)\bigr)$ nhân số hạng đứng trước. Với cách chọn quen thuộc $a_0 = 1/(2^n n!)$,
$$ J_n(x) = \sum_{j=0}^{\infty}\frac{(-1)^j}{j!\,(j + n)!}\left(\frac{x}{2}\right)^{2j+n} . $$ {#eq:bsl-series}
Đây là hàm Bessel cấp $n$. Với $n = 0$ chuỗi là $J_0 = 1 - x^2/4 + x^4/64 - x^6/2304 + \dots$, và nó hội tụ với mọi $x$. Tỉ số của hai số hạng liên tiếp giảm như $1/j^2$, nên cuối cùng giai thừa thắng. Với $x$ lớn chúng thắng muộn, và các tổng riêng bám theo $J_0$ một đoạn rồi chạy đi mất (@fig:bsl-series).

::: figure fig:bsl-series {fig=f4-10-series width=1}
Chuỗi của @eq:bsl-series cho $J_0$. (a) $J_0$ từ $x = 0$ tới $12$ (màu nhấn) và tổng của hai, bốn và tám số hạng đầu (nét đứt). Mỗi tổng bám theo $J_0$ rồi chạy ra $\pm\infty$; càng nhiều số hạng thì bám càng lâu. (b) Độ lớn của các số hạng $(x/2)^{2j}/(j!)^2$ tại $x = 1$ và tại $x = 8$ trên thang lôgarit. Tại $x = 1$ chúng giảm ngay từ đầu. Tại $x = 8$ chúng tăng tới khoảng 110 trước, và chỉ giảm sau $j = 4$.
:::

Đặt $x = 2\sqrt{z}$ vào chuỗi của $J_0$. Mỗi số hạng $(-1)^j(x/2)^{2j}/(j!)^2$ trở thành $(-z)^j/(j!)^2$, nên $J_0(2\sqrt{z}) = S(z)$, chuỗi của sợi xích treo trong @eq:stl-chain-series. Chương 8 đã gặp $J_0$ mà chưa gọi tên nó. Các không điểm $1{,}4458$, $7{,}6178$ và $18{,}7218$ của chuỗi ấy là $j^2/4$ với $j$ là các không điểm của $J_0$ ở dưới.

Lấy đạo hàm chuỗi từng số hạng, ta được hai quy tắc:
$$ J_0' = -J_1 , \qquad \bigl(xJ_1\bigr)' = xJ_0 . $$ {#eq:bsl-derivatives}
Chúng đóng vai trò của $(\cos x)' = -\sin x$ và $(\sin x)' = \cos x$.

::: example ex:bsl-j0-one (J0(1) từ chuỗi)
Tìm $J_0(1)$ tới sáu chữ số từ @eq:bsl-series.

*Ước lượng.* Hai số hạng đầu cho $1 - 1/4 = 0{,}75$, và số hạng thứ ba thêm $1/64$. Đáp số gần $0{,}77$.

*Lời giải.* Với $x = 1$ các số hạng là $(-1)^j/\bigl(4^j(j!)^2\bigr)$:
$$ J_0(1) = 1 - 0.25 + 0.015625 - 0.000434028 + 0.000006782 - 0.000000068 + \dots = 0.765198 . $$
Tổng của năm số hạng đầu là $0{,}76519775$. Số hạng thứ sáu làm nó thay đổi $6{,}8\times10^{-8}$, không chạm tới chữ số thứ sáu.

*Kiểm tra.* Các số hạng đổi dấu xen kẽ và nhỏ dần, nên sai số của một tổng riêng nhỏ hơn số hạng đầu tiên bị bỏ. Sau năm số hạng, đó là $6{,}8\times10^{-8}$, nên sáu chữ số là chắc chắn. Cũng con số này là $S(\tfrac{1}{4})$ của sợi xích treo.
:::

## Cấp không nguyên

Giai thừa $(j + n)!$ đòi $n$ nguyên. Một mặt trống hình quạt và các bài toán cầu ở nửa sau cần những cấp như $\tfrac{3}{2}$ và $\tfrac{1}{2}$. Hàm gamma đưa giai thừa tới mọi số dương:
$$ \Gamma(s) = \int_0^{\infty} t^{s-1}e^{-t}\,\mathrm{d}t , \qquad \Gamma(s + 1) = s\,\Gamma(s) , \qquad \Gamma(n + 1) = n! . $$ {#eq:bsl-gamma}
Quy tắc ở giữa đến từ một lần tích phân từng phần, và cùng với $\Gamma(1) = 1$ nó cho quy tắc cuối. Một giá trị khác là $\Gamma(\tfrac{1}{2}) = \sqrt{\pi}$, từ tích phân Gauss. Thay $(j + n)!$ bằng $\Gamma(j + \nu + 1)$, và @eq:bsl-series định nghĩa $J_\nu$ cho mọi cấp $\nu \ge 0$. Với $\nu = \tfrac{1}{2}$, chuỗi có tổng $J_{1/2}(x) = \sqrt{2/(\pi x)}\,\sin x$, một hàm sin nhỏ dần đúng theo $1/\sqrt{x}$.

## Nghiệm thứ hai

Với $n$ nguyên, nghiệm còn lại $s = -n$ không cho gì mới: chuỗi hóa ra là $(-1)^nJ_n$. Nghiệm thứ hai là hàm Bessel loại hai $Y_n$, và nó chứa một hàm lôgarit. Gần tâm, $Y_0$ xử sự như $(2/\pi)\ln(x/2)$, còn $Y_n$ với $n \ge 1$ tăng như $x^{-n}$ (@fig:bsl-functions). Giống $\ln r$ của mặt trống bị ấn, nó vô hạn tại $r = 0$. Vì thế một mặt trống không thủng lỗ chỉ dùng $J_n$. Một mặt trống có lỗ ở giữa, hay khoảng giữa hai ống lồng nhau, cần cả hai.

::: figure fig:bsl-functions {fig=f4-10-functions width=1}
Các hàm Bessel $J_0$ (màu nhấn), $J_1$ và $J_2$ (nét mảnh hơn), và $Y_0$ (nét đứt), từ $x = 0$ tới $20$. $J_0$ bắt đầu ở $1$, các hàm kia ở $0$; tất cả đều dao động với biên độ giảm chậm. $Y_0$ đi lên từ $-\infty$ ở tâm. Các chấm là không điểm của $J_0$.
:::

## Ở xa tâm

Với $x$ lớn, các số hạng $xy'$ và $n^2y$ trong @eq:bsl-bessel nhỏ so với $x^2y''$ và $x^2y$. Đặt $y = v/\sqrt{x}$. Một phép tính ngắn biến @eq:bsl-bessel thành
$$ v'' + \left(1 - \frac{n^2 - \tfrac{1}{4}}{x^2}\right)v = 0 . $$
Với $x$ lớn phân số này nhỏ, nên $v$ gần một hàm cosin của $x$. Khớp pha và biên độ với chuỗi thì khó hơn, và math3:N23 làm việc đó. Kết quả là
$$ J_n(x) \approx \sqrt{\frac{2}{\pi x}}\,\cos\left(x - \frac{n\pi}{2} - \frac{\pi}{4}\right) , \qquad x \gg 1 . $$ {#eq:bsl-large}
Với $n = \tfrac{1}{2}$ phân số bằng không, và dạng này đúng tuyệt đối, như hàm sin ở trên đã cho thấy.

Biên độ giảm như $1/\sqrt{x}$ là có lí do. Một gợn sóng lan ra từ hòn đá ném xuống ao mang năng lượng của nó quanh một vòng dài $2\pi r$. Năng lượng không đổi, nên bình phương độ cao giảm như $1/r$. Một mode là hai gợn sóng như thế, một chạy ra và một chạy vào, và $J_n$ là tổng của chúng.

$x$ phải lớn tới đâu? Tại $x = 1$ dạng này cho $0{,}780$, so với $J_0(1) = 0{,}765$, đã sai chưa tới \qty{2}{\%}. Tại $x = 10$ nó cho $-0{,}2468$, so với $-0{,}2459$ (@fig:bsl-tail). Với cấp lớn hơn, dạng này cần $x$ lớn hơn, vì phân số tăng theo $n^2$.

::: figure fig:bsl-tail {fig=f4-10-tail width=1 interactive=bsl-tail}
$J_0$ (màu nhấn) và dạng của nó ở xa tâm, @eq:bsl-large (nét đứt), từ $x = 0$ tới $30$. Gần tâm, dạng này chạy ra vô cùng, còn $J_0$ vẫn ở $1$. Qua khỏi không điểm đầu tiên, khó phân biệt hai đường. Các chấm tại $x = 5$ đánh dấu $J_0(5) = -0{,}1776$ và giá trị của dạng xa, $-0{,}1704$. Trong hình động, đặt cấp $n$ từ $0$ tới $3$, di chuyển điểm $x$, rồi đọc hai giá trị và hiệu của chúng.
:::

## Các không điểm

Trống cần các không điểm của $J_n$, những chỗ nó cắt trục hoành. Không điểm dương thứ $k$ của $J_n$ được viết là $j_{n,k}$. Vài không điểm đầu nằm trong @tbl:bsl-zeros, tính từ các hàm và đối chiếu với [@olver2026].

| $n$ | $j_{n,1}$ | $j_{n,2}$ | $j_{n,3}$ | $j_{n,4}$ |
| --- | --- | --- | --- | --- |
| 0 | 2,4048 | 5,5201 | 8,6537 | 11,7915 |
| 1 | 3,8317 | 7,0156 | 10,1735 | 13,3237 |
| 2 | 5,1356 | 8,4172 | 11,6198 | 14,7960 |
| 3 | 6,3802 | 9,7610 | 13,0152 | 16,2235 |

: Bốn không điểm đầu của $J_0$ tới $J_3$. {#tbl:bsl-zeros}

Ở xa, @eq:bsl-large đặt các không điểm ở nơi hàm cosin bằng không:
$$ j_{n,k} \approx \left(k + \frac{n}{2} - \frac{1}{4}\right)\pi . $$ {#eq:bsl-zeros-large}
Với $J_0$, công thức này cho $2{,}356$ ở không điểm đầu, thấp \qty{2}{\%}, và $11{,}781$ ở không điểm thứ tư, sai chưa tới $0{,}01$. Khoảng cách giữa các không điểm của $J_0$ là $3{,}115$, $3{,}134$, $3{,}138$ và $3{,}139$. Chúng không bằng nhau, nhưng tăng dần về $\pi$ (@fig:bsl-zeros). Giữa hai không điểm của $J_n$ luôn có một không điểm của $J_{n+1}$.

::: figure fig:bsl-zeros {fig=f4-10-zeros width=1}
Các không điểm của hàm Bessel. (a) Các không điểm $j_{n,k}$ của $J_0$ tới $J_3$, là các chấm trên bốn đường, với không điểm của $J_0$ màu nhấn. Các chấm của mỗi đường nằm xen giữa các chấm của đường bên dưới. (b) Khoảng cách giữa hai không điểm liên tiếp của $J_0$ (màu nhấn) và của $J_1$ theo $k$, tiến về $\pi$ (nét đứt). Khoảng cách của $J_0$ tăng dần về đó, còn của $J_1$ thì giảm dần.
:::

Phương trình theo bán kính @eq:bsl-sl có hàm trọng $r$, và các mode của nó trên một đĩa bán kính $a$ là $J_n(j_{n,k}r/a)$. Theo Chương 8, hai mode cùng $n$, khác $k$ thì trực giao với hàm trọng ấy. Chuẩn của chúng cần @eq:bsl-derivatives và thêm chút công sức (math3:N23):
$$ \int_0^a J_n\!\left(\frac{j_{n,k}\,r}{a}\right)J_n\!\left(\frac{j_{n,l}\,r}{a}\right)r\,\mathrm{d}r = \begin{cases} \tfrac{1}{2}a^2J_{n+1}(j_{n,k})^2 , & k = l , \\ 0 , & k \ne l . \end{cases} $$ {#eq:bsl-orthogonality}
Với các tích phân này, một hình dạng trên đĩa tách thành các mode Bessel, như một hình dạng trên dây đàn tách thành các hàm sin.

::: check chk:bsl-functions
1. Viết ba số hạng đầu của $J_1$ từ @eq:bsl-series, và kiểm tra $J_0' = -J_1$ trên chúng.
2. Dùng @eq:bsl-large để ước lượng $J_0(20)$, và @eq:bsl-zeros-large để ước lượng $j_{1,3}$. So sánh với $J_0(20) = 0{,}1670$ và @tbl:bsl-zeros.
3. Vì sao một mặt trống không thủng lỗ chỉ dùng được $J_n$ mà không dùng $Y_n$?
:::
