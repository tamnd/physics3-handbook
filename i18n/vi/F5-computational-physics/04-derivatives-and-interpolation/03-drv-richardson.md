---
title: Ngoại suy Richardson
source: content/F5-computational-physics/04-derivatives-and-interpolation/03-drv-richardson.md
source_hash: "bffb4bdc"
translator: agent
reviewed_by: ""
---

Sai phân trung tâm tốt nhất của hàm sin tại 1 có mười chữ số rưỡi đúng. Không có bước nào chắc chắn làm tốt hơn. Sai số làm tròn đặt ra mức sàn, và một bước nhỏ hơn chỉ nâng mức sàn đó lên. Muốn đi xa hơn, bạn cần một sai số cắt cụt nhỏ hơn ở một bước không nhỏ. Sai số của @eq:drv-central-error đã biết, chỉ trừ một hằng số, và như thế là đủ để khử nó.

## Khử số hạng chính

Giả sử $f$ có các đạo hàm liên tục tới cấp $2k + 3$ gần $x$. Khai triển $f(x + h)$ và $f(x - h)$ thành chuỗi Taylor, như trong @sec:drv-differences, và giữ nhiều số hạng hơn. Các lũy thừa chẵn của $h$ triệt tiêu trong hiệu, nên trong sai số chỉ còn các lũy thừa chẵn:

$$ D_0 f(x; h) = f'(x) + c_1 h^2 + c_2 h^4 + \dots + c_k h^{2k} + O(h^{2k+2}). $$ {#eq:drv-even}

Ở đây $D_0 f(x; h)$ là sai phân trung tâm với bước $h$, và $c_j = f^{(2j+1)}(x)/(2j + 1)!$. Các hằng số phụ thuộc vào $f$ và $x$ nhưng không phụ thuộc vào $h$. Phương pháp chỉ cần có vậy.

Viết @eq:drv-even cho các bước $h$ và $h/2$. Trong đẳng thức thứ hai, số hạng chứa $h^2$ nhỏ hơn bốn lần:

$$ \begin{aligned} D_0 f(x; h) &= f'(x) + c_1 h^2 + c_2 h^4 + \dots, \\ D_0 f(x; h/2) &= f'(x) + \tfrac14 c_1 h^2 + \tfrac1{16} c_2 h^4 + \dots \end{aligned} $$

Nhân dòng thứ hai với 4 rồi trừ đi dòng thứ nhất. Các số hạng chứa $c_1$ triệt tiêu, và còn lại $3f'(x)$, với sai số bậc $h^4$. Chia cho 3:

$$ D_0 f(x; h/2) + \frac{D_0 f(x; h/2) - D_0 f(x; h)}{3} = f'(x) - \frac14 c_2 h^4 + \dots $$ {#eq:drv-richardson-step}

Hai sai phân trung tâm bậc 2 cho một ước lượng bậc 4. Đó là *phép ngoại suy Richardson*. Cái tên nói lên việc nó làm: nó kéo dài các kết quả ở hai bước tới giá trị ở bước 0. Phương pháp cần dạng của @eq:drv-even, với một lũy thừa đã biết của $h$. Nó không cần các hằng số $c_j$.

## Bảng Richardson

Bước ngoại suy có thể lặp lại. Gọi $T_{i,0}$ là sai phân trung tâm với bước $h/2^i$. Mỗi cột tiếp theo loại bỏ lũy thừa chẵn kế tiếp:

$$ T_{i,j} = T_{i,j-1} + \frac{T_{i,j-1} - T_{i-1,j-1}}{4^j - 1}, \qquad 1 \le j \le i. $$ {#eq:drv-richardson-table}

Phần tử $T_{i,j}$ có sai số bậc $h^{2j+2}$, nếu $f$ có các đạo hàm mà @eq:drv-even cần. Với $j = 1$, quy tắc này chính là @eq:drv-richardson-step. Trong Go:

```go file=examples/F5/diff/diff.go region=richardson
// Richardson returns the table of Richardson extrapolation of the central
// difference. Row i starts with the central difference at the step h/2^i, and
// the entry in column j removes the term in h^(2j):
// T[i][j] = T[i][j-1] + (T[i][j-1] - T[i-1][j-1])/(4^j - 1).
func Richardson(f func(float64) float64, x, h float64, n int) [][]float64 {
    t := make([][]float64, n)
    for i := range t {
        t[i] = make([]float64, i+1)
        t[i][0] = Central(f, x, h)
        for j := 1; j <= i; j++ {
            q := math.Pow(4, float64(j)) - 1
            t[i][j] = t[i][j-1] + (t[i][j-1]-t[i-1][j-1])/q
        }
        h /= 2
    }
    return t
}
```

Phép thử dựng năm hàng cho hàm sin tại 1, bắt đầu từ $h = 0{,}4$. Nó in ra sai số của mỗi phần tử:

```go file=examples/F5/diff/diff_test.go region=richexample
func ExampleRichardson() {
    d := math.Cos(1)
    for _, row := range Richardson(math.Sin, 1, 0.4, 5) {
        s := make([]string, len(row))
        for j, v := range row {
            s[j] = fmt.Sprintf("%+.2e", v-d)
        }
        fmt.Println(strings.Join(s, "  "))
    }
    // Output:
    // -1.43e-02
    // -3.59e-03  -2.87e-05
    // -9.00e-04  -1.80e-06  -6.84e-09
    // -2.25e-04  -1.13e-07  -1.07e-10  -2.39e-13
    // -5.63e-05  -7.03e-09  -1.67e-12  -6.66e-16  +2.22e-16
}
```

Dọc cột thứ nhất, sai số giảm 4 lần sau mỗi hàng, như $h^2$. Dọc cột thứ hai, nó giảm 16 lần, và dọc cột thứ ba, 64 lần. Phần tử đầu tiên của cột thứ hai là $-2{,}87 \times 10^{-5}$. @eq:drv-richardson-step dự đoán $-c_2 h^4/4$ với $c_2 = \cos 1/120$ và $h = 0{,}4$, tức $-2{,}88 \times 10^{-5}$.

Ở hàng cuối, phần tử thứ tư sai $6{,}66 \times 10^{-16}$, tức sáu khoảng cách giữa các số dấu phẩy động gần 0,54. Phần tử thứ năm sai hai khoảng cách. Bước nhỏ nhất của hàng là 0,025, gấp ba nghìn lần bước trung tâm tốt nhất của @sec:drv-best-step. Ở một bước như vậy, sai số làm tròn của mỗi sai phân trung tâm nhỏ, không quá $\epsilon_\mathrm{m}\lvert f \rvert/(2h) = 3{,}7 \times 10^{-15}$. Bảng tốn mười lần tính hàm sin và được thêm khoảng bốn chữ số so với sai phân đơn tốt nhất.

Phép ngoại suy có khuếch đại sai số làm tròn một chút. Mỗi phần tử mới là một tổ hợp của hai phần tử cũ, với các trọng số $4^j/(4^j - 1)$ và $-1/(4^j - 1)$. Tổng độ lớn của chúng là $(4^j + 1)/(4^j - 1)$, bằng $5/3$ với $j = 1$ và gần 1 hơn sau đó. Qua ba cột, sai số làm tròn có thể tăng nhiều nhất 1,95 lần.

@fig:drv-richardson cho bốn cột đầu của một bảng dài hơn, mười một hàng bắt đầu từ $h = 0{,}8$. Trên các trục logarit, mỗi cột giảm dọc theo một đường thẳng, với hệ số góc 2, 4, 6 và 8. Các cột ngoại suy sớm chạm mức sai số làm tròn, gần $10^{-15}$. Ở các bước nhỏ nhất, sai số làm tròn lại tăng, như trong @fig:drv-vee.

::: figure fig:drv-richardson {fig=f5-04-richardson width=1}
Độ lớn sai số trong bốn cột đầu của bảng Richardson cho đạo hàm của hàm sin tại 1. Bảng có mười một hàng, bắt đầu từ bước $h = 0{,}8$. Mỗi phần tử được vẽ tại bước nhỏ nhất mà nó dùng. Các điểm rỗng màu đen là các sai phân trung tâm, có sai số giảm như $h^2$. Các điểm đặc màu đen đến từ một bước ngoại suy, với sai số giảm như $h^4$. Các điểm đặc màu nhấn đến từ hai bước, $h^6$, và các điểm rỗng màu nhấn đến từ ba bước, $h^8$. Các sai số dưới $10^{-16}$ không được vẽ.
:::

## Bậc suy từ ba bước

Không có đáp số đúng, bạn vẫn đo được bậc của một phương pháp. Giả sử kết quả của nó ở bước $h$ là $A + C h^p$, trong đó $A$ là giá trị đúng. Khi đó các kết quả $a$, $b$ và $c$ ở các bước $h$, $h/2$ và $h/4$ thỏa mãn

$$ a - b = C h^p (1 - 2^{-p}), \qquad b - c = C h^p 2^{-p} (1 - 2^{-p}). $$

Tỉ số của chúng là $2^p$, và các ẩn $A$ và $C$ đã biến mất:

$$ p = \log_2 \frac{a - b}{b - c}. $$ {#eq:drv-order}

Công thức đúng khi các bước đủ nhỏ để số hạng chính chiếm ưu thế, và đủ lớn để sai số làm tròn không đáng kể. Trong Go:

```go file=examples/F5/diff/diff.go region=order
// Order estimates the order p of a method from its results a, b and c at the
// steps h, h/2 and h/4, as the base-2 logarithm of (a - b)/(b - c).
func Order(a, b, c float64) float64 {
    return math.Log2((a - b) / (b - c))
}
```

Phép thử áp dụng nó cho sai phân tiến và sai phân trung tâm của hàm sin tại 1, với $h = 0{,}1$:

```go file=examples/F5/diff/diff_test.go region=orderexample
func ExampleOrder() {
    for _, m := range []struct {
        name string
        d    func(func(float64) float64, float64, float64) float64
    }{{"forward", Forward}, {"central", Central}} {
        a, b, c := m.d(math.Sin, 1, 0.1), m.d(math.Sin, 1, 0.05), m.d(math.Sin, 1, 0.025)
        fmt.Printf("%s: %.6f %.6f %.6f, order %.3f\n", m.name, a, b, c, Order(a, b, c))
    }
    // Output:
    // forward: 0.497364 0.519045 0.529728, order 1.021
    // central: 0.539402 0.540077 0.540246, order 1.999
}
```

Các bậc đo được là 1,021 và 1,999, gần với các bậc 1 và 2 của @sec:drv-differences. Đây là phép thử đầu tiên nên chạy với bất kì đoạn mã mới nào tính đạo hàm. Một chương trình lẽ ra có bậc 2 mà cho bậc 1 là có lỗi, kể cả khi các đáp số của nó trông có vẻ hợp lí.

Cũng ba kết quả đó cho phép ước lượng sai số. Sai số của $c$ là $C h^p 4^{-p}$, và nó bằng $(b - c)/(2^p - 1)$. Với sai phân trung tâm ở $h = 0{,}025$, điều này cho $-5{,}627 \times 10^{-5}$. Sai số thật là $-5{,}628 \times 10^{-5}$. Lấy $c$ trừ đi ước lượng đó lại chính là một bước ngoại suy Richardson.

## Ngoại suy Richardson cho cuộc chạy

Hãy thử một bước trên các thời điểm qua mốc của @sec:drv-differences ở mốc 50 m. Với $h = 20$ m, sai phân trung tâm là $(7{,}10 - 3{,}78)/40 = 0{,}0830$ s/m. Với $h = 10$ m, nó là 0,0825 s/m. @eq:drv-richardson-step cho $0{,}0825 + (0{,}0825 - 0{,}0830)/3 = 0{,}08233$ s/m, tức tốc độ 12,15 m/s. Bước này dịch tốc độ trung tâm 12,12 m/s về phía giá trị laser 12,22 m/s ở 51,27 m.

Độ bất định lại kể một câu chuyện khác. Hai sai phân dùng các thời điểm khác nhau. Sai phân này dùng 40 m và 60 m, sai phân kia dùng 30 m và 70 m. Vì thế sai số của chúng độc lập. Độ bất định của chúng là $\sqrt2 \times 0{,}02/20 = 1{,}41 \times 10^{-3}$ s/m và $\sqrt2 \times 0{,}02/40 = 7{,}1 \times 10^{-4}$ s/m. Giá trị ngoại suy là $(4D_{10} - D_{20})/3$, trong đó $D_{10}$ và $D_{20}$ là hai sai phân. Vậy độ bất định của nó là $\sqrt{16 \times (1{,}41 \times 10^{-3})^2 + (7{,}1 \times 10^{-4})^2}/3 = 1{,}90 \times 10^{-3}$ s/m.

Tốc độ là nghịch đảo, nên độ bất định của nó lớn gấp $v^2$ lần, tức 0,28 m/s. Ba ước lượng ở mốc 50 m bây giờ là

| Ước lượng | Tốc độ (m/s) | Độ bất định (m/s) |
| --- | --- | --- |
| trung tâm, $h = 20$ m | 12,05 | 0,10 |
| trung tâm, $h = 10$ m | 12,12 | 0,21 |
| Richardson từ cả hai | 12,15 | 0,28 |

Đi xuống bảng, tốc độ tăng và độ bất định của nó cũng tăng. Bước ngoại suy dịch tốc độ đi 0,025 m/s và làm độ bất định tăng 0,07 m/s. Hiệu của hai giá trị trung tâm cũng ước lượng sai số cắt cụt của giá trị ứng với bước thô, như ở phần trước. Với $h = 20$ m, nó là $(4/3)(0{,}0830 - 0{,}0825) = 6{,}7 \times 10^{-4}$ s/m, tức khoảng 0,10 m/s đối với tốc độ. Chính ước lượng này cũng có độ bất định, bằng $(4/3)\sqrt{(1{,}41 \times 10^{-3})^2 + (7{,}1 \times 10^{-4})^2} = 2{,}1 \times 10^{-3}$ s/m, tức 0,31 m/s. Vì vậy các thời điểm qua mốc không cho thấy có sai số cắt cụt; chúng chỉ cho biết nó không quá vài phần mười mét trên giây. Nếu nó gần 0,10 m/s thì với $h = 20$ m, nó lớn bằng độ bất định. Khi đó với $h = 10$ m, nó nhỏ hơn bốn lần, thấp hơn hẳn độ bất định, và phép ngoại suy không còn bao nhiêu để loại bỏ. Trên số liệu có nhiễu, nó chủ yếu khuếch đại nhiễu.

::: check chk:drv-richardson
1. Sai phân trung tâm của hàm sin tại 1 là 0,536707 ở $h = 0{,}2$ và 0,539402 ở $h = 0{,}1$. Tìm giá trị ngoại suy và sai số của nó.
2. Một phương pháp cho 1,2346; 1,2386 và 1,2396 ở các bước $h$, $h/2$ và $h/4$. Tìm bậc của nó và ước lượng giới hạn.
3. Với $f(x) = x\lvert x \rvert$ tại 0, sai phân trung tâm bằng $h$. Một bước của @eq:drv-richardson-step cho kết quả gì, và vì sao nó không đạt bậc 4?
:::
