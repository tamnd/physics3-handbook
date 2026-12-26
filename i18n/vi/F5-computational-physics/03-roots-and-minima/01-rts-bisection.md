---
title: Phương pháp chia đôi
source: content/F5-computational-physics/03-roots-and-minima/01-rts-bisection.md
source_hash: "935b47e8"
translator: agent
reviewed_by: ""
---

Một *nghiệm* của hàm $f$ là một số $r$ sao cho $f(r) = 0$. Mọi phương trình một ẩn đều có thể đưa về dạng này. Phương trình Kepler của sao chổi Encke vào ngày 1 tháng 1 năm 2027 trở thành

$$ f(E) = E - e\sin E - M = 0, $$ {#eq:rts-kepler-f}

với $e = 0{,}8470858$ và $M = -0{,}209720$. Ở đây $M$ là dị thường trung bình $347{,}98°$ của phần mở đầu, lấy bằng $347{,}98° - 360°$ rồi đổi sang radian. Hàm `kepler2027` trong các bài kiểm thử dựng hàm $f$ này từ quỹ đạo trong `kepler.go`. Cách an toàn nhất để tìm nghiệm của nó cũng là cách lâu đời nhất.

## Khoảng chứa nghiệm

Phương pháp chia đôi cần một *khoảng chứa nghiệm*: hai số $a < b$ tại đó $f$ có dấu trái nhau. Quy tắc làm cho khoảng chứa nghiệm có ích là định lí giá trị trung gian (math3:N1). Nếu $f$ liên tục trên $[a, b]$ và $f(a)$, $f(b)$ trái dấu, thì $f$ có ít nhất một nghiệm giữa $a$ và $b$. Cả hai điều kiện đều cần. Hàm $1/x$ âm tại $-1$ và dương tại 2, nhưng không có nghiệm nào; nó không liên tục tại 0. Một khoảng chứa nghiệm cũng có thể chứa ba nghiệm, hay năm nghiệm, và khi đó phương pháp chia đôi tìm ra một trong số đó.

Với phương trình Kepler, rất dễ tìm một khoảng chứa nghiệm. Tại $E = -\pi$ sin bằng 0, nên $f(-\pi) = -\pi - M = -2{,}932$. Tại $E = 0$ thì $f(0) = -M = 0{,}2097$. Hai dấu khác nhau, nên có một nghiệm trong $[-\pi, 0]$. Đạo hàm $f'(E) = 1 - e\cos E$ dương với mọi $E$ khi $e < 1$. Vậy $f$ tăng liên tục, và nghiệm đó là duy nhất.

## Chia đôi

Phương pháp chia đôi lấy trung điểm $m = (a + b)/2$ và xét dấu của $f(m)$. Nếu dấu đó trùng với dấu của $f(a)$, nghiệm nằm trong $[m, b]$, và $m$ trở thành $a$ mới. Nếu không, nghiệm nằm trong $[a, m]$, và $m$ trở thành $b$ mới. Trong cả hai trường hợp, khoảng chứa nghiệm ngắn đi một nửa. @fig:rts-bisection cho thấy bốn bước đầu với phương trình Kepler. Trung điểm thứ nhất là $-1{,}5708$, tại đó $f = -0{,}5140$, nên khoảng trở thành $[-1{,}5708; 0]$. Trung điểm thứ hai là $-0{,}7854$, tại đó $f = 0{,}0233$, nên khoảng trở thành $[-1{,}5708; -0{,}7854]$. Thêm hai bước nữa cho $[-0{,}9817; -0{,}7854]$, bằng một phần mười sáu khoảng ban đầu.

::: figure fig:rts-bisection {fig=f5-03-bisection width=1}
Phương pháp chia đôi với phương trình Kepler của sao chổi Encke vào ngày 1 tháng 1 năm 2027, $f(E) = E - e\sin E - M$ với $e = 0{,}84709$ và $M = -0{,}20972$. Đường cong là $f$, và chấm trên trục là nghiệm của nó, $E = -0{,}8411$. Năm thanh dưới đồ thị là các khoảng chứa nghiệm trước bước thứ nhất và sau mỗi bước trong bốn bước đầu, từ $[-\pi, 0]$ xuống tới $[-0{,}9817; -0{,}7854]$. Vạch trên mỗi thanh đánh dấu trung điểm của nó, nơi $f$ sẽ được tính tiếp theo.
:::

Trong Go:

```go file=examples/F5/roots/roots.go region=bisect
// Bisect halves the bracket [a, b] until it is no longer than tol, and returns
// its midpoint and the number of halvings. f(a) and f(b) must differ in sign.
func Bisect(f func(float64) float64, a, b, tol float64) (float64, int, error) {
    if a > b {
        a, b = b, a
    }
    fa, fb := f(a), f(b)
    switch {
    case fa == 0:
        return a, 0, nil
    case fb == 0:
        return b, 0, nil
    case (fa > 0) == (fb > 0):
        return 0, 0, ErrBracket
    }
    n := 0
    for b-a > tol {
        m := a + (b-a)/2
        if m <= a || m >= b {
            break // no float64 left between a and b
        }
        fm := f(m)
        n++
        if fm == 0 {
            return m, n, nil
        }
        if (fm > 0) == (fa > 0) {
            a, fa = m, fm
        } else {
            b = m
        }
    }
    return a + (b-a)/2, n, nil
}
```

Có ba chi tiết đáng chú ý. Phép thử `(fm > 0) == (fa > 0)` so sánh dấu mà không cần nhân. Tích `fa*fm` của hai giá trị cỡ $10^{-200}$ sẽ bị tràn dưới về 0 và mất dấu. Hàm từ chối một khoảng không đổi dấu và trả về `ErrBracket`, vì chia đôi một khoảng như thế sẽ cho một kết quả sai mà không có cảnh báo nào. Và vòng lặp dừng khi không còn số `float64` nào giữa $a$ và $b$, nên nó không thể chạy mãi, dù `tol` là bao nhiêu.

## Hội tụ nhanh tới đâu

Sau $n$ lần chia đôi, khoảng chứa nghiệm có độ dài $(b - a)/2^n$. Nghiệm nằm trong khoảng đó, và trung điểm cách nó không quá nửa độ dài. Vậy sai số của trung điểm sau $n$ lần chia đôi thỏa mãn

$$ \lvert x_n - r \rvert \le \frac{b - a}{2^{n+1}}. $$ {#eq:rts-bisect-bound}

Cận này đúng với mọi hàm $f$ liên tục và đổi dấu ở hai đầu; trong nó không có đạo hàm nào. Cận giảm một nửa sau mỗi bước. Một phương pháp mà sai số giảm theo một hệ số cố định ở mỗi bước được gọi là hội tụ *tuyến tính*, và phương pháp chia đôi hội tụ như thế với hệ số 1/2. Nó được thêm một chữ số nhị phân mỗi bước. Vì $\log_2 10 = 3{,}32$, nó được thêm một chữ số thập phân sau mỗi 3,32 bước.

Cận này cho biết trước bạn cần bao nhiêu bước. Vòng lặp của `Bisect` chạy cho tới khi $(b - a)/2^n \le \mathrm{tol}$. Điều đó có nghĩa là $2^n \ge (b - a)/\mathrm{tol}$, nên

$$ n = \left\lceil \log_2 \frac{b - a}{\mathrm{tol}} \right\rceil. $$ {#eq:rts-bisect-steps}

Với khoảng $[-\pi, 0]$ và $\mathrm{tol} = 10^{-12}$ ta có $\log_2(\pi \times 10^{12}) = 41{,}51$, nên $n = 42$. Bài kiểm thử cho kết quả khớp:

```go file=examples/F5/roots/roots_test.go region=bisectexample
func ExampleBisect() {
    f, _, m := kepler2027()
    fmt.Printf("M = %.6f\n", m)
    for _, tol := range []float64{1e-12, 0} {
        x, n, err := Bisect(f, -math.Pi, 0, tol)
        fmt.Printf("tol %g: E = %.15f after %d halvings, %v\n", tol, x, n, err)
    }
    // Output:
    // M = -0.209720
    // tol 1e-12: E = -0.841141184491239 after 42 halvings, <nil>
    // tol 0: E = -0.841141184491346 after 51 halvings, <nil>
}
```

Khoảng cuối cùng có độ dài $\pi/2^{42} = 7{,}1 \times 10^{-13}$. Trung điểm cách nghiệm $1{,}08 \times 10^{-13}$, nằm trong cận $3{,}6 \times 10^{-13}$. Vậy dị thường tâm sai là $E = -0{,}841141184491$, tức $311{,}81°$, với mọi chữ số in ra đều đúng.

## Khi nào thì dừng

Dung sai phải là một giá trị mà phép tính số có thể đạt tới. Gần $E = -0{,}84$, khoảng cách giữa các số dấu phẩy động là $2^{-53} = 1{,}1 \times 10^{-16}$ (@sec:flt-floats). Không khoảng chứa nghiệm nào có thể ngắn hơn một khoảng cách. Với $\mathrm{tol} = 0$, ở dòng thứ hai của bài kiểm thử, vòng lặp lẽ ra sẽ chia đôi cho tới khi không còn số nào giữa $a$ và $b$. Nó dừng sớm hơn thế. Tại trung điểm thứ 51, giá trị $f$ tính được đúng bằng 0, và hàm trả về điểm đó. Điểm này trùng với nghiệm ở cả 15 chữ số in ra.

Bản thân giá trị $f$ tính được cũng đã bị làm tròn. Gần nghiệm, các số hạng $E$, $e\sin E$ và $M$ mỗi số mang một sai số cỡ $10^{-16}$, và tổng của chúng gần 0. Vì thế dấu tính được của $f$ có thể sai ở bất cứ đâu mà $\lvert f \rvert$ thật nhỏ hơn khoảng $10^{-16}$. Vì ở đó $f' = 0{,}435$, dải này rộng cỡ vài lần $10^{-16}$ theo $E$. Ở trong dải đó, không phương pháp nào biết được mình đang ở phía nào của nghiệm. Một quy tắc hợp lí là dừng khi khoảng chứa nghiệm chỉ còn rộng vài khoảng cách. Với một nghiệm có độ lớn $\lvert r \rvert$, hãy dùng dung sai không nhỏ hơn khoảng $4\epsilon_\mathrm{m}\lvert r \rvert$.

Một dung sai tuyệt đối cố định có thể không dùng được với các nghiệm lớn. Gần $10^{6}$, khoảng cách là $1{,}2 \times 10^{-10}$, nên dung sai $10^{-12}$ là không thể đạt tới. `Bisect` vẫn dừng, nhờ phép thử khoảng rỗng, nhưng dung sai đã mất ý nghĩa. Với một nghiệm chưa biết độ lớn, có thể dùng dung sai hỗn hợp $\mathrm{tol} = t_\mathrm{a} + t_\mathrm{r}\lvert x \rvert$, gồm một phần tuyệt đối $t_\mathrm{a}$ và một phần tương đối $t_\mathrm{r}$.

## Những gì phương pháp chia đôi không làm được

Phương pháp chia đôi cần sự đổi dấu. Một nghiệm kép, như nghiệm 1 của $f(x) = (x - 1)^2$, chạm trục mà không cắt qua, nên không có khoảng chứa nghiệm nào. Các nghiệm trong mặt phẳng phức và các hệ nhiều phương trình cũng không có khoảng chứa nghiệm. Để tìm được một khoảng chứa nghiệm, bạn có thể bước dọc theo $x$ và theo dõi sự đổi dấu. Một bước quá lớn có thể nhảy qua hai nghiệm nằm gần nhau, vì dấu đổi hai lần giữa hai điểm lấy mẫu.

Khi các điều kiện của nó được thỏa mãn, phương pháp chia đôi không bao giờ thất bại, và chi phí của nó biết trước. Bốn mươi hai lần chia đôi, mỗi lần tính $f$ một lần, là rẻ khi mỗi lần tính $f$ mất một micrô giây. Nó trở nên đắt khi mỗi lần tính $f$ là một mô phỏng chạy trong một giờ. Mục sau tìm ra một phương pháp chỉ cần bảy bước.

::: check chk:rts-bisection
1. Chia đôi $f(x) = x^2 - 2$ trên $[1, 2]$ bằng tay trong ba bước. Khoảng chứa nghiệm sau mỗi bước là gì, và trung điểm của nó có thể cách $\sqrt2$ bao xa?
2. Cần bao nhiêu lần chia đôi để đưa một khoảng dài 1 xuống $10^{-6}$? Xuống $10^{-9}$?
3. Chạy phương pháp chia đôi với $1/x$ trên $[-1, 2]$. Nó trả về gì, và vì sao đó không phải là nghiệm?
:::
