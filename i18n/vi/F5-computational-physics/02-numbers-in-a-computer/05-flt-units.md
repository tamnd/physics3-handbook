---
title: Đơn vị rút gọn
source: content/F5-computational-physics/02-numbers-in-a-computer/05-flt-units.md
source_hash: "bd0d0753"
translator: agent
reviewed_by: ""
---

Mỗi mô hình có những thang đo riêng: một độ dài, một thời gian, một năng lượng mà các phương trình của nó làm nổi bật. Đo mọi đại lượng theo các thang ấy thì các hằng số biến mất khỏi phương trình. Khi đó các số mà chương trình gặp đều cỡ 1. Mục này làm việc đó cho hai mô hình: con lắc và các nguyên tử argon. Sau đó nó xét xem các đơn vị như thế giúp gì cho sai số làm tròn và không giúp được gì.

## Con lắc

Một con lắc đơn có chiều dài $L$ tuân theo
$$ \frac{d^2\theta}{dt^2} = -\frac{g}{L} \sin\theta , $$ {#eq:flt-pendulum}
với một chất điểm gắn trên thanh cứng, không có ma sát. Hai hằng số chỉ xuất hiện qua tỉ số $g/L$, và căn bậc hai của nghịch đảo tỉ số này là một thời gian. Ta đo thời gian bằng đơn vị đó, $t = \tilde t \sqrt{L/g}$. Mỗi đạo hàm theo $t$ trở thành $\sqrt{g/L}$ nhân với đạo hàm theo $\tilde t$. Vậy đạo hàm cấp hai nhận thêm thừa số $g/L$, và thừa số này khử thừa số ở vế phải:
$$ \frac{d^2\theta}{d\tilde t^2} = -\sin\theta . $$ {#eq:flt-pendulum-reduced}
Không còn tham số nào. Chu kì tính theo đơn vị này chỉ phụ thuộc biên độ $\theta_0$. Nó có một biểu thức đóng nhờ trung bình số học-hình học $M(a, b)$, giới hạn chung của hai dãy $a_{n+1} = (a_n + b_n)/2$ và $b_{n+1} = \sqrt{a_n b_n}$:

```go file=examples/F5/floats/units.go region=period
// Period returns the period of a pendulum with the amplitude theta0 (in
// radians, below pi), in units of sqrt(L/g). It uses the mean of Gauss:
// T = 2 pi / M(1, cos(theta0/2)).
func Period(theta0 float64) float64 {
    a, b := 1.0, math.Cos(theta0/2)
    for math.Abs(a-b) > 1e-15*a {
        a, b = (a+b)/2, math.Sqrt(a*b)
    }
    return 2 * math.Pi / a
}
```

Trung bình này hội tụ nhanh tới mức năm hoặc sáu vòng lặp đã đạt đủ độ chính xác. Ví dụ in chu kì ở ba biên độ:

```go file=examples/F5/floats/units_test.go region=periodexample
func ExamplePeriod() {
    for _, deg := range []float64{10, 90, 170} {
        fmt.Printf("%3.0f %.4f\n", deg, Period(deg*math.Pi/180))
    }
    // Output:
    //  10 6.2952
    //  90 7.4163
    // 170 15.3270
}
```

Một lần chạy dùng được cho mọi con lắc. Với thanh dài 1 m và $g = 9{,}80665$ m/s², đơn vị là $\sqrt{L/g} = 0{,}31933$ s. Khi đó một dao động nhỏ kéo dài $2\pi \times 0{,}31933 = 2{,}0064$ s, còn dao động biên độ 90° kéo dài $7{,}4163 \times 0{,}31933 = 2{,}3683$ s. Với thanh dài 4 m, đơn vị tăng gấp đôi, và mọi chu kì cũng thế. @fig:flt-scales (a) vẽ toàn bộ đường cong.

## Argon

Hai nguyên tử argon hút nhau yếu khi ở xa và đẩy nhau mạnh khi các lớp vỏ của chúng chồng lên nhau. Thế Lennard-Jones mô tả điều này bằng hai hằng số: độ sâu $\varepsilon$ của giếng thế và khoảng cách $\sigma$ tại đó thế năng đổi dấu:
$$ U(r) = 4\varepsilon \left[ \left( \frac{\sigma}{r} \right)^{12} - \left( \frac{\sigma}{r} \right)^{6} \right] . $$ {#eq:flt-lj}
Trong mô phỏng argon lỏng bằng động lực học phân tử, Rahman dùng $\varepsilon/k_\mathrm{B} = 120$ K và $\sigma = 0{,}34$ nm [@rahman1964]. Cùng với khối lượng $m = 39{,}948$ u $= 6{,}6335 \times 10^{-26}$ kg, ba thang đo của mô hình xác định một đơn vị thời gian:
$$ \tau = \sigma \sqrt{\frac{m}{\varepsilon}} = 2.151 \times 10^{-12}\ \mathrm{s} . $$ {#eq:flt-tau}
Các đơn vị dựng từ các thang đo của một mô hình theo cách này là các **đơn vị rút gọn** của nó. Độ dài đo bằng $\sigma$, năng lượng bằng $\varepsilon$, khối lượng bằng $m$, thời gian bằng $\tau$ và nhiệt độ bằng $\varepsilon/k_\mathrm{B}$. Định luật Newton cho mỗi nguyên tử, $m\,\ddot{\mathbf r} = -\nabla U$, giữ nguyên dạng khi mọi hằng số bằng 1. Thế năng trở thành $U^* = 4(r^{*-12} - r^{*-6})$, với $r^* = r/\sigma$:

```go file=examples/F5/floats/units.go region=lj
// LJ returns the Lennard-Jones potential 4 (r^-12 - r^-6) at the
// distance r, in units of epsilon, with r in units of sigma.
func LJ(r float64) float64 {
    s6 := 1 / (r * r * r * r * r * r)
    return 4 * (s6*s6 - s6)
}
```

Cực tiểu của nó nằm tại $r^* = 2^{1/6} = 1{,}1225$, với $U^* = -1$, như @fig:flt-scales (b) cho thấy. Argon lỏng sôi ở 87,3 K dưới áp suất một atmôtphe, tức là $T^* = 87{,}3/120 = 0{,}7275$. Các số của một mô phỏng trong các đơn vị này nằm trong khoảng từ 0,1 đến 10.

Trong đơn vị SI, cùng mô phỏng đó sẽ chứa những khối lượng cỡ $10^{-26}$ kg, khoảng cách cỡ $10^{-10}$ m và lực cỡ $10^{-11}$ N. Số hạng $(\sigma/r)^{12}$ thì vô hại. Nhưng một chương trình tính $r^{12}$ theo mét sẽ gặp số cỡ $10^{-113}$. Số đó nằm sâu trong miền của `float64`, nhưng ở ngoài miền của `float32`, nơi số dương nhỏ nhất là $1{,}4 \times 10^{-45}$:

```go file=examples/F5/floats/units_test.go region=argon
func Example_argon() {
    const u, kB = 1.66053906660e-27, 1.380649e-23 // kg, J/K
    m, eps, sigma := 39.948*u, 120*kB, 0.34e-9    // argon: kg, J, m
    fmt.Printf("tau = %.4g s\n", sigma*math.Sqrt(m/eps))
    r := float32(0.38e-9) // a distance in metres, in float32
    r6 := r * r * r * r * r * r
    fmt.Println(r6, 1/(r6*r6), LJ(0.38/0.34))
    // Output:
    // tau = 2.151e-12 s
    // 0 +Inf -0.9993172807181516
}
```

Lũy thừa sáu của 0,38 nm, bằng $3{,}0 \times 10^{-57}$ m⁶, tràn dưới thành 0 trong `float32`, và nghịch đảo bình phương của nó thành `+Inf`. Trong đơn vị rút gọn, cùng khoảng cách đó là 1,1176, và thế năng tại đó là $-0{,}99932$.

::: figure fig:flt-scales {fig=f5-02-scales width=1}
Hai mô hình trong đơn vị rút gọn. (a) Chu kì $T$ của con lắc theo đơn vị $\sqrt{L/g}$, theo biên độ $\theta_0$, tính bằng `Period`. Đường nét đứt là chu kì của dao động nhỏ, $2\pi$; tại 90°, chu kì là 7,42. (b) Thế Lennard-Jones theo đơn vị $\varepsilon$, theo khoảng cách tính bằng đơn vị $\sigma$. Cực tiểu của nó bằng $-1$ tại $r/\sigma = 2^{1/6}$. Với $\varepsilon/k_\mathrm{B} = 120$ K và $\sigma = 0{,}34$ nm, đường (b) là mô hình argon mà Rahman đã dùng [@rahman1964].
:::

## Đơn vị rút gọn sửa được gì và không sửa được gì

Chúng sửa được ba điều. Thứ nhất là miền giá trị: các số nằm gần 1, nên tích của vài số trong đó không tràn trên hay tràn dưới, dù trong `float32` hay `float64`. Thứ hai là số tham số. Con lắc của @eq:flt-pendulum-reduced không có tham số nào. Một chất lưu gồm các nguyên tử Lennard-Jones có hai tham số thay vì năm: $T^*$ và mật độ $\rho^* = n\sigma^3$. Một lần chạy trong đơn vị rút gọn dùng được cho mọi chất khí mà mô hình mô tả được, ở nhiệt độ và mật độ tương ứng. Thứ ba là dễ đọc. Khoảng cách 1,5 cho biết hai nguyên tử cách nhau một đường kính rưỡi, còn giá trị 1000 trong một bảng cho thấy ngay có chỗ sai.

Chúng không sửa được sai số làm tròn. Đổi đơn vị là nhân mọi số cùng loại với một hằng số. Khoảng cách tương đối của một số dấu phẩy động không phụ thuộc độ lớn của nó. Vì thế sai số tương đối của mỗi phép tính vẫn đúng như @eq:flt-model. Hiệu của hai số gần nhau giữ nguyên $\kappa$ của @eq:flt-kappa, vì $\kappa$ là tỉ số của các số cùng loại. Trong bất kì đơn vị nào, năng lượng của một chất lỏng cũng là tổng của nhiều số hạng mang cả hai dấu. Sai số làm tròn của nó vẫn như cũ. Đổi kết quả về SI còn tốn thêm một lần làm tròn cho mỗi số. Đơn vị rút gọn giữ các số trong miền và giữ chương trình dễ đọc. Sự triệt tiêu vẫn cần các cách chữa của @sec:flt-cancellation.

::: check chk:flt-units
1. Một con lắc dài 0,25 m dao động với biên độ nhỏ. Chu kì của nó là bao nhiêu giây? Lấy $\sqrt{L/g}$ từ bài.
2. Một lần chạy mô phỏng argon trong đơn vị rút gọn kéo dài $t^* = 1000$. Khoảng thời gian đó là bao nhiêu giây?
3. Chương trình của @eq:flt-climb có chính xác hơn không nếu lấy $GM/R$ làm đơn vị năng lượng? Vì sao?
:::
