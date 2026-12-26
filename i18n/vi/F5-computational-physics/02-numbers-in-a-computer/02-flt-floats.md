---
title: Số dấu phẩy động
source: content/F5-computational-physics/02-numbers-in-a-computer/02-flt-floats.md
source_hash: "60254320"
translator: agent
reviewed_by: ""
---

Nhà vật lí viết $6{,}674 \times 10^{-11}$ thay vì một dãy dài các chữ số không. Các chữ số mang độ chính xác, còn lũy thừa của mười mang độ lớn. Một số dấu phẩy động làm điều tương tự trong cơ số 2. Hầu hết mọi số trong cuốn sách này là một `float64`, dạng 64 bit của chuẩn IEEE 754 [@ieee2019]. Mọi bộ xử lý thông dụng đều thực hiện dạng này bằng mạch điện.

## Dạng binary64

Một `float64` có ba trường trong 64 bit: một bit dấu $s$, một số mũ $e$ gồm 11 bit và một phần phân số $f$ gồm 52 bit. Với $1 \le e \le 2046$, số đó là
$$ x = (-1)^s \left(1 + \frac{f}{2^{52}}\right) 2^{e - 1023} . $$ {#eq:flt-binary64}
Thừa số trong ngoặc nằm từ 1 tới 2, không tính 2. Chữ số 1 đứng đầu của nó không được lưu, nên dạng này có 53 bit độ chính xác trong 52 bit phân số. Số mũ được lưu sau khi cộng thêm độ dời 1023, để nó không cần dấu riêng. Các lũy thừa của 2 chạy từ $2^{-1022}$ đến $2^{1023}$. Go đọc các trường bằng `math.Float64bits`, hàm trả về 64 bit dưới dạng một `uint64`:

```go file=examples/F5/floats/floats.go region=parts
// Parts splits x into its sign bit, its biased exponent (11 bits)
// and its fraction (52 bits).
func Parts(x float64) (sign, exp, frac uint64) {
    b := math.Float64bits(x)
    return b >> 63, b >> 52 & 0x7ff, b & (1<<52 - 1)
}
```

Toán tử `>>` dịch các bit sang phải, còn `&` giữ các bit bằng 1 ở cả hai số. Vậy `b >> 52 & 0x7ff` đưa số mũ xuống cuối và giữ 11 bit của nó. Một `float32` có cùng cách sắp xếp với 8 bit số mũ và 23 bit phân số, nên nó giữ 24 bit độ chính xác.

::: example ex:flt-tenth (0,1 trong hệ nhị phân)
Tìm số `float64` gần 1/10 nhất, các trường của nó và sai số của nó.

*Số mũ.* $1/10 = 1{,}6 \times 2^{-4}$, và $1 \le 1{,}6 < 2$. Vậy $e - 1023 = -4$ và $e = 1019$.

*Phần phân số.* Trong hệ nhị phân, $0{,}6 = 0{,}1001\,1001\,1001\dots_2$, bốn chữ số 1001 lặp lại mãi. Phần phân số giữ 52 chữ số, mười ba nhóm bốn chữ số, viết trong hệ mười sáu là $\mathtt{9999999999999}$. Các chữ số sau chỗ cắt bắt đầu bằng 1001, lớn hơn nửa đơn vị của chữ số cuối, nên số được làm tròn lên thành $\mathtt{999999999999a}$.

*Chương trình.* `Parts` cho cùng kết quả:

```go file=examples/F5/floats/floats_test.go region=partsexample
func ExampleParts() {
    s, e, f := Parts(0.1)
    fmt.Printf("sign %d, exponent %d, fraction %#x\n", s, e, f)
    fmt.Printf("%.55f\n", 0.1)
    // Output:
    // sign 0, exponent 1019, fraction 0x999999999999a
    // 0.1000000000000000055511151231257827021181583404541015625
}
```

*Sai số.* Mọi `float64` là một phân số có mẫu là một lũy thừa của 2, nên nó có một dạng thập phân chính xác và hữu hạn. Dòng thứ hai in ra cả 55 chữ số thập phân của nó. Số được lưu lớn hơn 1/10 một lượng $5{,}55 \times 10^{-18}$, tức sai số tương đối $5{,}55 \times 10^{-17}$. Đó là một phần tư của $2^{-52}$.
:::

::: figure fig:flt-bits {fig=f5-02-bits width=1}
64 bit của số `float64` gần 0,1 nhất, xếp thành hai hàng, mỗi hàng 32 bit. Bit dấu là 0. Mười một bit của số mũ, 01111111011, ghi số 1019. Phần phân số gồm 52 bit, lặp lại 1001 và kết thúc bằng 1010, nơi mẫu đã được làm tròn lên. Giá trị là $(1 + f/2^{52}) \times 2^{1019 - 1023}$.
:::

## Khoảng cách giữa các số dấu phẩy động

Giữa hai lũy thừa của 2, chẳng hạn $2^k$ và $2^{k+1}$, @eq:flt-binary64 cho $2^{52}$ số cách đều nhau. Khoảng cách giữa chúng là $2^{k - 52}$. Ở lũy thừa tiếp theo của 2, khoảng cách tăng gấp đôi. @fig:flt-number-line cho thấy quy luật này trong một dạng thu nhỏ với 3 bit phân số, ở đó mỗi đoạn chứa 8 số. Hàm `Spacing` hỏi thư viện số `float64` kế tiếp ở trên $\lvert x \rvert$ và trả về khoảng cách:

```go file=examples/F5/floats/floats.go region=spacing
// Spacing returns the gap from |x| to the next float64 above it.
func Spacing(x float64) float64 {
    x = math.Abs(x)
    return math.Nextafter(x, math.Inf(1)) - x
}
```

```go file=examples/F5/floats/floats_test.go region=spacingexample
func ExampleSpacing() {
    for _, x := range []float64{1, 1e8, 1e16, 0} {
        fmt.Println(x, Spacing(x))
    }
    // Output:
    // 1 2.220446049250313e-16
    // 1e+08 1.4901161193847656e-08
    // 1e+16 2
    // 0 5e-324
}
```

::: figure fig:flt-number-line {fig=f5-02-number-line width=1 interactive=flt-spacing}
Các số của một dạng dấu phẩy động thu nhỏ với 3 bit phân số, từ 0 đến 8. Mỗi đoạn từ một lũy thừa của 2 tới lũy thừa kế tiếp chứa tám số cách đều nhau. Vì thế khoảng cách tăng gấp đôi ở mỗi lũy thừa của 2. Nó là 1/8 từ 1 đến 2, 1/4 từ 2 đến 4 và 1/2 từ 4 đến 8. Không có số nào nằm giữa 0 và 1/4. Một `float64` có cùng quy luật với $2^{52}$ số trong mỗi đoạn. Trong bản động, một thanh trượt đặt độ lớn của một số, và hình cho thấy các số lân cận của nó trong `float64` cùng khoảng cách giữa chúng.
:::

Khoảng cách ở trên 1 là *epsilon máy*,
$$ \epsilon_\mathrm{m} = 2^{-52} = 2.220446 \times 10^{-16} . $$ {#eq:flt-epsilon}
Với một số có độ lớn bất kì, khoảng cách bằng $\epsilon_\mathrm{m}$ nhân với lũy thừa lớn nhất của 2 không vượt quá số đó. Vậy với một số *chuẩn*, tức số có $1 \le e \le 2046$,
$$ \tfrac12\,\epsilon_\mathrm{m} \lvert x \rvert < \operatorname{gap}(x) \le \epsilon_\mathrm{m} \lvert x \rvert . $$ {#eq:flt-gap}
Gần $10^{8}$, khoảng cách là $1{,}49 \times 10^{-8}$, và gần $10^{16}$ nó là 2. Khoảng cách tương đối như nhau ở mọi độ lớn, sai khác không quá 2 lần, như hình (b) của @fig:flt-spacing cho thấy. Vì thế một `float64` mang khoảng 16 chữ số thập phân có nghĩa, vì $53 \log_{10} 2 = 15{,}95$. Mọi số nguyên tới $2^{53} = 9\,007\,199\,254\,740\,992$ đều chính xác. Trên đó khoảng cách là 2, và $2^{53} + 1$ được làm tròn về $2^{53}$. Với một `float32`, epsilon máy là $2^{-23} = 1{,}19 \times 10^{-7}$, khoảng 7 chữ số.

## Làm tròn tới số gần nhất

Kết quả của một phép tính hiếm khi là một số dấu phẩy động. Khi đó chuẩn yêu cầu lấy số dấu phẩy động gần kết quả chính xác nhất. Khi hai số cách đều, ta chọn số lân cận có bit cuối bằng 0. Vì thế quy tắc này có tên làm tròn tới số gần nhất, cách đều thì về số chẵn. Viết $\mathrm{fl}(x)$ cho số dấu phẩy động gần số thực $x$ nhất. Vì $x$ nằm cách nó không quá nửa khoảng cách, @eq:flt-gap cho
$$ \lvert \mathrm{fl}(x) - x \rvert \le \tfrac12\,\epsilon_\mathrm{m} \lvert x \rvert , $$ {#eq:flt-round}
với điều kiện $\lvert x \rvert$ nằm trong khoảng chuẩn, từ $2^{-1022}$ tới số dấu phẩy động lớn nhất. Cận này đúng với mọi số như thế. Sai số của một số không được chọn để nằm đúng trên một số dấu phẩy động thì giống sai số của một màn hình làm tròn số đọc. Nó nằm ở bất kì đâu trong nửa khoảng cách, không nghiêng về phía nào. Khi đó @eq:ins-rectangular cho nó độ lệch chuẩn $\operatorname{gap}/\sqrt{12}$.

Những số thập phân nào là chính xác? Đó là những số có phần lẻ là tổng của vài lũy thừa của 1/2, như 0,5 và 0,375. Các số 0,1; 0,2 và 0,3 thì không, và việc làm tròn chúng lộ ra trong một tổng:

```go file=examples/F5/floats/floats_test.go region=tenths
func Example_tenths() {
    a, b := 0.1, 0.2
    fmt.Println(a+b, a+b == 0.3)
    fmt.Println(0.1 + 0.2) // constants: exact sum, then one rounding
    // Output:
    // 0.30000000000000004 false
    // 0.3
}
```

Dòng đầu cộng hai số dấu phẩy động, mỗi số đã được làm tròn, rồi làm tròn tổng của chúng. Kết quả là số dấu phẩy động ở ngay trên số gần 0,3 nhất. Dòng thứ hai là một cái bẫy của Go: `0.1 + 0.2` là tổng của hai hằng số. Trình biên dịch cộng các hằng số một cách chính xác và chỉ làm tròn một lần, khi nó cần một `float64`. Vì thế một phép kiểm thử viết bằng hằng số có thể đạt trong khi cùng tổng đó với các biến lại không đạt. Cộng 0,1 mười lần vào một `float64` cho 0,9999999999999999, số dấu phẩy động ngay dưới 1, thiếu $2^{-53}$.

## Khoảng giá trị

Các số mũ 0 và 2047 có nghĩa đặc biệt. Số `float64` hữu hạn lớn nhất là $(2 - 2^{-52}) \times 2^{1023} = 1{,}797693 \times 10^{308}$, còn số chuẩn nhỏ nhất là $2^{-1022} = 2{,}225074 \times 10^{-308}$. Dưới nó, với trường số mũ bằng 0, là các số dưới chuẩn. Chúng bỏ chữ số 1 ẩn và giữ khoảng cách cố định ở $2^{-1074}$, khoảng $4{,}9 \times 10^{-324}$. Độ chính xác tương đối của chúng giảm khi chúng nhỏ đi, đó là phần nằm ngang của hình (a) của @fig:flt-spacing. Một kết quả vượt quá số lớn nhất trở thành `+Inf` hoặc `-Inf`. Một kết quả không xác định, như $\infty - \infty$ hay $0/0$, trở thành `NaN`, "không phải một số", và nó thậm chí không bằng chính nó. Số mũ 2047 chứa cả hai loại này.

::: figure fig:flt-spacing {fig=f5-02-spacing width=1}
Khoảng cách giữa các số `float64` lân cận. (a) Khoảng cách ở trên $\lvert x \rvert$ theo $\lvert x \rvert$, trên các trục lôgarit từ $10^{-320}$ đến $10^{308}$. Trên số chuẩn nhỏ nhất, $2^{-1022}$, khoảng cách tăng tỉ lệ với $\lvert x \rvert$ và bằng $2^{-52}$ tại 1. Dưới nó, khoảng cách giữ ở $2^{-1074}$. (b) Khoảng cách chia cho $\epsilon_\mathrm{m} x$, với $x$ từ 1 đến 16 trên một trục lôgarit. Trên mỗi đoạn giữa hai lũy thừa của 2, nó giảm từ 1 tới hơi cao hơn 1/2, và nhảy trở lại ở lũy thừa kế tiếp của 2.
:::

Khoảng giá trị đủ rộng cho gần như mọi đại lượng vật lí trong đơn vị SI. Bình phương khối lượng electron, khoảng $8{,}3 \times 10^{-61}$ kg², còn xa các giới hạn. Rắc rối đến từ các bước trung gian: $e^{710}$ và $171!$ đã bị tràn, còn tích của nhiều xác suất nhỏ thì bị tràn dưới về 0. Nửa sau của chương đưa ra cách chữa thông thường, đó là đo mỗi đại lượng bằng những đơn vị hợp với mô hình.

::: check chk:flt-floats
1. Dấu, trường số mũ $e$ và phần phân số của số `float64` chứa $-2{,}5$ là gì?
2. Khoảng cách giữa $10^{3}$ và số `float64` kế tiếp là bao nhiêu? Dùng @eq:flt-gap để chặn nó, rồi tìm nó chính xác từ lũy thừa của 2 ở dưới $10^{3}$.
3. Số 0,625 có được lưu chính xác không? Còn 0,7 thì sao?
:::
