---
title: Sai số làm tròn trong một phép tính
source: content/F5-computational-physics/02-numbers-in-a-computer/03-flt-roundoff.md
source_hash: "f1b2a361"
translator: agent
reviewed_by: ""
---

Một lần làm tròn tốn nhiều nhất nửa khoảng cách, khoảng một phần $10^{16}$. Một mô hình làm tròn hàng tỉ lần. Mục này chặn sai số của một phép tính, rồi theo dõi nó qua một tổng, phép tính dài đơn giản nhất. Ở đó nó có thể lớn dần hoặc tự triệt tiêu trung bình.

## Mô hình của một phép tính

Chuẩn IEEE yêu cầu $+$, $-$, $\times$, $/$ và căn bậc hai cho số dấu phẩy động gần kết quả chính xác nhất. Vậy với hai số dấu phẩy động $a$ và $b$, @eq:flt-round cho
$$ \mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta) , \qquad \lvert \delta \rvert \le \tfrac12\,\epsilon_\mathrm{m} , $$ {#eq:flt-model}
trong đó $\circ$ là một trong bốn phép tính. Mô hình đúng chừng nào kết quả chính xác nằm trong khoảng chuẩn, không tràn trên và không tràn dưới. Nó chỉ mô tả việc làm tròn của riêng phép tính này. Các sai số đã có sẵn trong $a$ và $b$ được mang theo và không thuộc về $\delta$.

Lấy tổng của @sec:flt-floats. Hai số dấu phẩy động 0,1 và 0,2 cộng lại đúng bằng $0{,}30000000000000001665\dots$, nằm chính giữa hai số lân cận, nên ta chọn số chẵn, $0{,}30000000000000004441\dots$. Điều đó cho $\delta = 9{,}25 \times 10^{-17} = 0{,}417\,\epsilon_\mathrm{m}$, nằm trong cận. Kết quả khác 3/10 một lượng bằng $1{,}48 \times 10^{-16}$ lần giá trị của nó. Trong đó, $0{,}925 \times 10^{-16}$ đến từ phép cộng và $0{,}555 \times 10^{-16}$ đến từ việc làm tròn 0,1 và 0,2, tất cả theo cùng một chiều.

Go tuân theo mô hình này trên các máy của cuốn sách, với một ngoại lệ. Đặc tả cho phép trình biên dịch gộp một tích và một tổng, `x*y + z`, thành một phép tính chỉ làm tròn một lần. Trên một số bộ xử lý, nó làm thế. Kết quả gộp như vậy chính xác hơn, nhưng có thể khác ở bit cuối so với cùng dòng đó trên một máy khác. Các số của chương này lấy từ một máy `amd64`, nơi Go không gộp trừ khi được yêu cầu.

## Sai số của một tổng

Tổng thường cộng các số hạng theo thứ tự:

```go file=examples/F5/sums/sums.go region=plain
// Plain adds the numbers in order.
func Plain(xs []float64) float64 {
    s := 0.0
    for _, x := range xs {
        s += x
    }
    return s
}
```

Gọi $\hat S_k$ là tổng riêng mà vòng lặp giữ sau $k$ số hạng, và $S$ là tổng chính xác. Bước $k$ cộng $x_k$ vào $\hat S_{k-1}$ rồi làm tròn, với sai số $e_k = \hat S_k - (\hat S_{k-1} + x_k)$. Bước đầu cộng vào 0 nên chính xác. Cộng các bước lại cho đúng $\hat S_n - S = e_2 + e_3 + \dots + e_n$, và mỗi $\lvert e_k \rvert$ không quá nửa khoảng cách tại $\hat S_k$. Vậy
$$ \lvert \hat S_n - S \rvert \le \sum_{k=2}^{n} \tfrac12 \operatorname{gap}(\hat S_k) \le \tfrac12\,\epsilon_\mathrm{m} \sum_{k=2}^{n} \lvert \hat S_k \rvert , $$ {#eq:flt-sum-bound}
với các điều kiện của @eq:flt-model. Sai số của một bước do độ lớn của tổng riêng quyết định, không phải do độ lớn của số hạng. Nếu $n$ số hạng cùng dấu có độ lớn $\bar x$, thì $\hat S_k \approx k \bar x$, và cận tăng như $\epsilon_\mathrm{m} n^2 \bar x/4$. Một số hạng nhỏ cộng vào một tổng lớn chỉ giữ lại những chữ số chạm tới chữ số cuối của tổng. Phần còn lại bị mất.

::: example ex:flt-basel (Tổng của $1/k^2$ theo chiều xuôi và chiều ngược)
Tổng $\sum_{k=1}^{N} 1/k^2$ tiến tới $\pi^2/6$. Hãy cộng nó với $N = 10^6$ bằng `float32`, từ $k = 1$ trở lên và từ $k = N$ trở xuống, rồi so với tổng riêng chính xác, 1,644933067.

*Chương trình.* `Basel32` của `examples/F5/sums` cộng `1 / float32(k*k)` theo một trong hai thứ tự. Nó trả về 1,6447253 theo chiều xuôi và 1,6449330 theo chiều ngược:

```go file=examples/F5/sums/sums_test.go region=baselexample
func ExampleBasel32() {
    fmt.Printf("%.7f %.7f\n", Basel32(1000000, true), Basel32(1000000, false))
    // Output:
    // 1.6447253 1.6449330
}
```

*Chiều xuôi.* Tổng vượt 1 ngay từ đầu, nên khoảng cách của `float32` tại tổng là $2^{-23} = 1{,}19 \times 10^{-7}$ suốt phần còn lại của vòng lặp. Một số hạng nhỏ hơn nửa khoảng cách đó, $2^{-24}$, bị làm tròn mất. Điều đó xảy ra từ $k = 4097$ trở đi, và tổng không còn thay đổi từ đó. Các số hạng từ 2897 đến 4095 nằm giữa nửa khoảng cách và một khoảng cách, nên mỗi số hạng cộng thêm cả một khoảng cách. Cùng với các lần làm tròn nhỏ hơn trước đó, chúng đẩy tổng vượt lên $3{,}5 \times 10^{-5}$ tại $k = 4096$. Sau đó tổng mất toàn bộ phần đuôi, $1/4096 - 1/N$ ở bậc nhất. Sai số tại $N = 10^6$ là $-2{,}077 \times 10^{-4}$, và chỉ bốn chữ số đầu là đúng.

*Chiều ngược.* Các số hạng nhỏ gặp một tổng nhỏ, nên các phép cộng đầu tiên gần như không mất gì. Sai số là $-8{,}15 \times 10^{-8}$, nhỏ hơn một khoảng cách.

*Quy tắc.* Cộng các số hạng cùng dấu từ số nhỏ nhất trở lên. @fig:flt-basel cho thấy sai số với $N$ từ 10 đến $10^6$.
:::

::: figure fig:flt-basel {fig=f5-02-basel width=1}
Sai số của $\sum_{k=1}^{N} 1/k^2$ cộng bằng `float32`, theo $N$, trên các trục lôgarit. Chấm đặc: chiều xuôi, từ $k = 1$ trở lên. Chấm rỗng: chiều ngược, từ $k = N$ trở xuống. Từ $k = 4097$ trở đi, mỗi số hạng nhỏ hơn nửa khoảng cách $2^{-23}$ của `float32` gần 1,64. Vì thế tổng xuôi không còn thay đổi (đường thẳng đứng nét đứt), và sai số của nó tăng tới $2{,}1 \times 10^{-4}$. Sai số của tổng ngược luôn dưới một khoảng cách, $2^{-23}$ (đường nằm ngang nét đứt), ở mọi $N$.
:::

## Tổng Kahan

Đôi khi thứ tự không giúp được gì, như với các số hạng có cả hai dấu hay các số đến lần lượt từng số một. Khi đó một biến thứ hai có thể giữ lại phần mà mỗi phép cộng làm mất. Đây là tổng bù của William Kahan [@kahan1965]:

```go file=examples/F5/sums/sums.go region=kahan
// Kahan adds the numbers in order and carries in c the part of each
// term that the addition to s lost.
func Kahan(xs []float64) float64 {
    s, c := 0.0, 0.0
    for _, x := range xs {
        y := x - c      // the term with the last loss put back
        t := s + y      // the low digits of y are lost here
        c = (t - s) - y // the part of y that did not reach t, negated
        s = t
    }
    return s
}
```

Trong số học chính xác, $c$ luôn bằng 0. Với số dấu phẩy động, $t - s$ là phần của $y$ đã tới được tổng, và nó được tính chính xác. Lấy nó trừ $y$ còn lại phần bị mất, với dấu đổi ngược (@fig:flt-kahan). Số hạng tiếp theo nhận lại phần đó trước khi được cộng. Một trình biên dịch rút gọn $(t - s) - y$ thành 0 theo đại số sẽ phá hỏng phương pháp. Go giữ thứ tự các phép tính dấu phẩy động như được viết, nên mã chạy đúng như nó đang có. Cái giá là bốn phép tính cho mỗi số hạng thay vì một. Đổi lại, cận sai số trở thành $(\epsilon_\mathrm{m} + O(n \epsilon_\mathrm{m}^2)) \sum \lvert x_k \rvert$ [@higham2002]. Với $n \epsilon_\mathrm{m} \ll 1$, cận đó không tăng theo $n$. Phép kiểm thử `TestPlainKahan` cộng bốn số hạng $10^{-16}$ vào 1. `Plain` trả về 1, vì mỗi số hạng nhỏ hơn nửa khoảng cách ở trên 1. `Kahan` trả về $1 + 4 \times 10^{-16}$ làm tròn tới số dấu phẩy động gần nhất.

::: figure fig:flt-kahan {fig=f5-02-kahan width=1}
Một bước của tổng Kahan. Mỗi số dấu phẩy động được vẽ thành 53 chữ số nhị phân của nó, đặt theo lũy thừa của 2 của các chữ số. Số hạng $y$ nhỏ hơn tổng $s$ $2^{20}$ lần. Tổng $t = s + y$ giữ 53 chữ số, nên 20 chữ số thấp của $y$ bị mất (tô bóng). Biến $c = (t - s) - y$ giữ đúng các chữ số đó với dấu đổi ngược. Bước tiếp theo trừ $c$ khỏi số hạng của nó.
:::

## Bước ngẫu nhiên của sai số làm tròn

Trong thực tế, sai số của một tổng dài lớn cỡ nào? Lấy một triệu số giữa 0 và 1. Một bộ sinh số tên là SplitMix64 cho cùng các số trên mọi máy, nên các lần chạy có thể lặp lại. Mỗi số là một số nguyên $m$ nhân $2^{-53}$. Vì vậy tổng chính xác có thể tìm bằng các số nguyên. Hàm phụ `run` trong các phép kiểm thử của `examples/F5/sums` cộng chúng theo cả hai cách và so với tổng đó. Với $N = 10^6$, tổng thường lệch $-1{,}148 \times 10^{-8}$ và tổng Kahan lệch $-1{,}743 \times 10^{-11}$. Cận của @eq:flt-sum-bound, với các khoảng cách thật, là $1{,}894 \times 10^{-5}$. Tổng thường tốt hơn cận của nó khoảng 1650 lần.

Lí do là các sai số $e_k$ có cả hai dấu. Giả sử mỗi sai số độc lập với các sai số khác và trải đều trên đoạn nửa khoảng cách ở mỗi phía. Khi đó mỗi sai số có độ lệch chuẩn $\operatorname{gap}(\hat S_k)/\sqrt{12}$, theo @eq:ins-rectangular. Các phương sai của chúng cộng lại theo @eq:prp-law, và tổng sai số hành xử như một bước ngẫu nhiên:
$$ \sigma(\hat S_n - S) \approx \left( \sum_{k=2}^{n} \frac{\operatorname{gap}(\hat S_k)^2}{12} \right)^{1/2} . $$ {#eq:flt-walk}
Với một triệu số, công thức này cho $1{,}247 \times 10^{-8}$, gần với sai số tìm được. @fig:flt-sum-error cho thấy sự phù hợp ấy ở mọi $N$ từ 10 đến $10^6$. Vì $\hat S_k$ tăng như $k$, @eq:flt-walk tăng như $N^{3/2}$ trong khi cận tăng như $N^2$. Sai số của tổng Kahan luôn dưới nửa khoảng cách của tổng cuối cùng.

::: figure fig:flt-sum-error {fig=f5-02-sum-error width=1}
Sai số $E$ của tổng $N$ số giữa 0 và 1, theo $N$, trên các trục lôgarit. Các số như nhau ở mọi lần chạy, và tổng chính xác được tìm bằng các số nguyên. Chấm đặc: tổng thường. Chấm rỗng: tổng Kahan. Đường liền là ước lượng bước ngẫu nhiên của @eq:flt-walk, còn đường nét đứt là cận của @eq:flt-sum-bound. Tại $N = 10^6$, tổng thường lệch $1{,}15 \times 10^{-8}$ và ước lượng là $1{,}25 \times 10^{-8}$. Cận là $1{,}89 \times 10^{-5}$, và tổng Kahan lệch $1{,}7 \times 10^{-11}$.
:::

@eq:flt-walk là một mô hình có điều kiện, và các điều kiện đó có thể không thỏa. Các lần làm tròn phải độc lập, không nghiêng về phía nào. Tổng xuôi của @ex:flt-basel vi phạm cả hai. Mọi số hạng sau 4096 bị làm tròn xuống trọn độ lớn của nó, nên các sai số đều cùng một dấu và cộng dồn đầy đủ. Đồng hồ của Patriot cũng vi phạm chúng. Nó nhân số đếm với cùng một phần mười đã bị cắt, nên sai số của một phần mười được tính 3,6 triệu lần, luôn theo một chiều. Một phép tính lặp lại trên cùng các số, hay các số hạng nhỏ hơn nửa khoảng cách, làm sai số làm tròn trở nên hệ thống. Khi đó cận, chứ không phải bước ngẫu nhiên, mới là ước lượng trung thực.

::: check chk:flt-roundoff
1. Chặn $\delta$ cho tích của hai số dấu phẩy động gần 3 và 7. Cận của sai số tuyệt đối của tích lớn hơn hay nhỏ hơn $10^{-15}$?
2. Một tổng $10^4$ số hạng dương gần 1 được tính bằng `float64`. Nêu cận của @eq:flt-sum-bound với một chữ số, và ước lượng bước ngẫu nhiên nếu lấy mỗi khoảng cách bằng $\epsilon_\mathrm{m} \hat S_k$.
3. Vì sao tổng ngược của @ex:flt-basel không ngừng thay đổi?
:::
