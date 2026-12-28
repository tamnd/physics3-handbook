---
title: Bước tốt nhất
source: content/F5-computational-physics/04-derivatives-and-interpolation/02-drv-best-step.md
source_hash: "9e09afec"
translator: agent
reviewed_by: ""
---

Các hàng dưới cùng của bảng trong @sec:drv-differences phá vỡ quy tắc rằng bước nhỏ hơn cho sai số nhỏ hơn. Nguyên nhân nằm ở phép tính số, không nằm ở lí thuyết. Mục này cộng sai số làm tròn vào sai số cắt cụt và tìm bước làm tổng của chúng nhỏ nhất.

## Sai số làm tròn trong một sai phân

Máy tính không giữ các giá trị đúng của $f$. Giả sử mỗi giá trị tính được có sai số tương đối không quá $\epsilon_\mathrm{m}/2$, như một giá trị làm tròn đúng (@sec:flt-floats). Khi đó, gần $x$, sai số tuyệt đối của nó không quá $\epsilon_\mathrm{m}\lvert f(x) \rvert/2$. Sai phân tiến lấy hiệu của hai giá trị như vậy. Với $h$ nhỏ, chúng gần nhau, và theo bổ đề Sterbenz thì chính phép trừ là chính xác (@sec:flt-cancellation). Nhưng các sai số mà hai giá trị mang theo vẫn còn đó. Trong trường hợp xấu nhất, chúng cộng dồn, và tử số sai tới $\epsilon_\mathrm{m}\lvert f \rvert$. Phép chia cho $h$ sau đó cũng chia sai số này cho $h$.

Vậy sai phân tiến mang một sai số làm tròn tới $\epsilon_\mathrm{m}\lvert f \rvert/h$. Sai số này cộng thêm vào sai số cắt cụt $h f''(\xi)/2$ của @eq:drv-forward-error. Với $h$ nhỏ, ta có thể lấy $f''$ tại $x$, và khi đó tổng sai số bị chặn bởi

$$ E_+(h) = \frac{h}{2}\lvert f'' \rvert + \frac{\epsilon_\mathrm{m}}{h}\lvert f \rvert. $$ {#eq:drv-forward-bound}

Số hạng thứ nhất giảm khi $h$ nhỏ đi, còn số hạng thứ hai tăng. Trên đồ thị với các trục logarit, mỗi số hạng là một đường thẳng, với hệ số góc $+1$ và $-1$. Tổng của chúng có hình chữ V.

Cận này nhỏ nhất ở chỗ đạo hàm của nó theo $h$ bằng không, tức tại $\lvert f'' \rvert/2 = \epsilon_\mathrm{m}\lvert f \rvert/h^2$. Điều đó cho *bước tốt nhất* và giá trị của cận tại đó,

$$ h_+ = \sqrt{\frac{2\epsilon_\mathrm{m}\lvert f \rvert}{\lvert f'' \rvert}}, \qquad E_+(h_+) = \sqrt{2\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'' \rvert}. $$ {#eq:drv-forward-best}

Tại bước tốt nhất, hai số hạng bằng nhau. Với hàm sin tại 1, ta có $\lvert f \rvert = \lvert f'' \rvert = \sin 1$. Vậy $h_+ = \sqrt{2\epsilon_\mathrm{m}} = 2{,}11 \times 10^{-8}$, và cận bằng $1{,}77 \times 10^{-8}$. So với $\cos 1 = 0{,}540$, đó là $3{,}3 \times 10^{-8}$. Sai phân tiến tốt nhất có bảy tới tám chữ số đúng, khoảng một nửa trong mười sáu chữ số mà một số `float64` lưu được.

Sai phân trung tâm làm tốt hơn. Tử số của nó cũng mang sai số làm tròn tới $\epsilon_\mathrm{m}\lvert f \rvert$, nhưng được chia cho $2h$. Cùng với sai số cắt cụt của @eq:drv-central-error, cận là

$$ E_0(h) = \frac{h^2}{6}\lvert f''' \rvert + \frac{\epsilon_\mathrm{m}}{2h}\lvert f \rvert. $$ {#eq:drv-central-bound}

Đạo hàm của nó theo $h$ bằng không tại $h\lvert f''' \rvert/3 = \epsilon_\mathrm{m}\lvert f \rvert/(2h^2)$. Vậy

$$ h_0 = \left(\frac{3\epsilon_\mathrm{m}\lvert f \rvert}{2\lvert f''' \rvert}\right)^{1/3}, \qquad E_0(h_0) = \frac{h_0^2}{2}\lvert f''' \rvert. $$ {#eq:drv-central-best}

Tại $h_0$, số hạng làm tròn gấp đôi số hạng cắt cụt. Với hàm sin tại 1, $\lvert f''' \rvert = \cos 1$, và $h_0 = (1{,}5\,\epsilon_\mathrm{m}\tan 1)^{1/3} = 8{,}03 \times 10^{-6}$. Cận bằng $1{,}74 \times 10^{-11}$, ứng với sai số tương đối $3{,}2 \times 10^{-11}$. Sai phân trung tâm tốt nhất có khoảng mười chữ số rưỡi đúng.

## Hai hình chữ V

@fig:drv-vee vẽ sai số của cả hai sai phân theo bước, cùng với hai cận. Ở bên phải mỗi bước tốt nhất, các điểm đi theo đường của sai số cắt cụt, sát ngay dưới cận. Ở bên trái, sai số làm tròn chiếm ưu thế. Ở đó các điểm tản mát bên dưới đường đi lên của cận, vì cận ứng với trường hợp xấu nhất. Sai số của hai giá trị $f$ có thể triệt tiêu một phần, và triệt tiêu bao nhiêu thì tùy vào may rủi của phép làm tròn.

::: figure fig:drv-vee {fig=f5-04-vee width=1 interactive=drv-best-step}
Độ lớn sai số của sai phân tiến (điểm rỗng) và sai phân trung tâm (điểm đặc màu nhấn) của hàm sin tại 1. Bước $h$ chạy từ 1 xuống $10^{-15}$, mỗi lần nửa bậc thập phân. Các đường nét đứt là các cận @eq:drv-forward-bound và @eq:drv-central-bound, còn các đường chấm đánh dấu các bước tốt nhất $2{,}11 \times 10^{-8}$ và $8{,}03 \times 10^{-6}$. Các giá trị được tính bằng một hàm sin khác với hàm trong phép thử Go, nên trong vùng làm tròn chúng khác với bảng của phép thử đó. Trong hình động, một thanh trượt đặt bước, và ô hiển thị cho số chữ số đúng mà mỗi cận cho phép.
:::

May rủi ấy lộ ra khi cùng một thương được tính bằng hai hàm sin khác nhau. Hình được vẽ bằng một hàm khác với hàm trong phép thử Go. Ở $h = 10^{-8}$, hình cho sai số tiến $3{,}1 \times 10^{-10}$, trong khi phép thử của @sec:drv-differences cho $-1{,}08 \times 10^{-8}$. Cả hai đều nằm trong cận $E_+ = 1{,}77 \times 10^{-8}$. Dưới bước tốt nhất, sai số không dự đoán được, chỉ bị chặn.

Hình động cho phép bạn trượt bước dọc theo trục. Ô hiển thị cho số chữ số đúng mà mỗi cận cho phép, $-\lg(E/\lvert f' \rvert)$. Ở $h = 10^{-2}$, sai phân trung tâm đã có 4,8 chữ số và sai phân tiến có 2,1 chữ số. Ở $h = 10^{-12}$, cả hai đều giảm xuống dưới bốn chữ số.

## Bước tốt nhất trong Go

Hai bước tốt nhất suy ra từ @eq:drv-forward-best và @eq:drv-central-best. Mã Go viết chúng bằng hằng số `U`, tức $\epsilon_\mathrm{m}/2 = 2^{-53}$:

```go file=examples/F5/diff/diff.go region=beststep
// BestForward returns the step 2√(U|f|/|f2|) at which the forward difference
// has the smallest bound h|f2|/2 + 2U|f|/h on its error, and that bound. Here
// f and f2 are the function and its second derivative at x.
func BestForward(f, f2 float64) (h, e float64) {
    h = 2 * math.Sqrt(U*math.Abs(f)/math.Abs(f2))
    return h, h*math.Abs(f2)/2 + 2*U*math.Abs(f)/h
}

// BestCentral returns the step (3U|f|/|f3|)^(1/3) at which the central
// difference has the smallest bound h²|f3|/6 + U|f|/h on its error, and that
// bound. Here f and f3 are the function and its third derivative at x.
func BestCentral(f, f3 float64) (h, e float64) {
    h = math.Cbrt(3 * U * math.Abs(f) / math.Abs(f3))
    return h, h*h*math.Abs(f3)/6 + U*math.Abs(f)/h
}
```

Phép thử lấy hàm sin tại 1 và so sánh mỗi cận với sai số tại bước tốt nhất:

```go file=examples/F5/diff/diff_test.go region=bestexample
func ExampleBestCentral() {
    d := math.Cos(1)
    h, e := BestForward(math.Sin(1), -math.Sin(1))
    fmt.Printf("forward: h = %.2e, bound %.2e, error %+.2e\n", h, e, Forward(math.Sin, 1, h)-d)
    h, e = BestCentral(math.Sin(1), -math.Cos(1))
    fmt.Printf("central: h = %.2e, bound %.2e, error %+.2e\n", h, e, Central(math.Sin, 1, h)-d)
    // Output:
    // forward: h = 2.11e-08, bound 1.77e-08, error -9.07e-09
    // central: h = 8.03e-06, bound 1.74e-11, error -8.40e-12
}
```

Cả hai sai số đều nằm trong cận của chúng, vào khoảng một nửa mỗi cận. Bước trung tâm tốt nhất cho sai số nhỏ hơn khoảng 1000 lần so với bước tiến tốt nhất, với một bước lớn hơn 380 lần.

## Quy tắc chọn bước

Các bước tốt nhất cần $f''$ hoặc $f'''$, mà bạn không biết khi đang ước lượng $f'$. Trong thực tế, chỉ cần một độ lớn thô là đủ, vì cận khá phẳng gần cực tiểu của nó. Giả sử $f$ và các đạo hàm của nó có độ lớn xấp xỉ nhau, như hàm sin tại 1. Khi đó các bước tốt nhất gần $\sqrt{\epsilon_\mathrm{m}} = 1{,}5 \times 10^{-8}$ đối với sai phân tiến và $\epsilon_\mathrm{m}^{1/3} = 6{,}1 \times 10^{-6}$ đối với sai phân trung tâm.

Các con số này giả thiết rằng $f$ biến đổi trên một thang khoảng 1 theo $x$. Nếu $f$ biến đổi trên một thang $L$, mỗi đạo hàm mang thêm một thừa số cỡ $1/L$. Khi đó các bước tốt nhất tỉ lệ với $L$. Một bước cũng phải lớn hơn nhiều so với khoảng cách giữa các số dấu phẩy động gần $x$, vào khoảng $\epsilon_\mathrm{m}\lvert x \rvert$. Nếu không, $x + h$ bị làm tròn thành $x$. Một cách chọn thông dụng là $h = \sqrt{\epsilon_\mathrm{m}}\max(\lvert x \rvert, 1)$ đối với sai phân tiến và $\epsilon_\mathrm{m}^{1/3}\max(\lvert x \rvert, 1)$ đối với sai phân trung tâm. Cách chọn này giả thiết rằng $f$ biến đổi trên thang $\lvert x \rvert$ hoặc thang 1, lấy thang nào lớn hơn.

## Bước mà máy tính thực hiện

Chính tổng $x + h$ cũng bị làm tròn. Lấy $x = 1$ và $h = 10^{-10}$. Khoảng cách giữa 1 và số dấu phẩy động kế tiếp là $\epsilon_\mathrm{m} = 2{,}2 \times 10^{-16}$, nên phép làm tròn có thể dịch $x + h$ đi tới $1{,}1 \times 10^{-16}$. Điều đó làm bước thay đổi tới $1{,}1 \times 10^{-6}$ lần chính nó. Một thương chia cho $h$ sẽ mang thêm một sai số tương đối cỡ đó.

Vì vậy `Forward` chia cho `xp - x`, tức bước giữa hai số dấu phẩy động mà nó đã dùng. Giả sử $x > 0$ và $0 < h \le x$. Khi đó `xp` nằm giữa $x$ và $2x$, và bổ đề Sterbenz làm cho `xp - x` chính xác. Thương khi đó là hệ số góc chính xác giữa hai số dấu phẩy động, và chỉ các giá trị của $f$ mang sai số làm tròn. Điều tương tự đúng với `Backward` và `Central`.

Số liệu đo không bị làm tròn ở chữ số thứ mười sáu, nhưng chúng có sai số riêng. Trong cuộc chạy của @sec:drv-differences, mỗi thời điểm có độ bất định 0,02 s. Đại lượng đó đóng vai trò của $\epsilon_\mathrm{m}\lvert f \rvert/2$ trong @eq:drv-forward-bound. So với các thời điểm cỡ 5 s, nó bằng $4 \times 10^{-3}$, lớn hơn $10^{13}$ lần $\epsilon_\mathrm{m}/2$. Vì thế bước tốt nhất cho các thời điểm qua mốc tính bằng mét, chứ không phải một phần trăm triệu của thang. Nửa sau của chương sẽ trở lại với việc chọn bước cho số liệu có nhiễu.

::: check chk:drv-best-step
1. Chứng tỏ rằng hai số hạng của @eq:drv-forward-bound bằng nhau tại bước $h_+$ của @eq:drv-forward-best.
2. Trong độ chính xác đơn, `float32`, epsilon máy là $2^{-23} = 1{,}19 \times 10^{-7}$. Tìm bước tiến tốt nhất cho hàm sin tại 1, và số chữ số đúng mà nó cho.
3. Một người dùng $h = 10^{-12}$ cho sai phân trung tâm của hàm sin tại 1. @eq:drv-central-bound cho phép sai số bao nhiêu, và nó so với bảng của @sec:drv-differences thế nào?
:::
