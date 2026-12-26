---
title: Sự triệt tiêu
source: content/F5-computational-physics/02-numbers-in-a-computer/04-flt-cancellation.md
source_hash: "040f47a3"
translator: agent
reviewed_by: ""
---

Sai số làm tròn nhỏ so với con số chứa nó. Khi trừ hai số gần nhau, các chữ số đầu trùng nhau và mất đi. Hiệu thì nhỏ, nhưng vẫn mang nguyên sai số của hai số ban đầu. Mục này đo lượng mất mát đó, chỉ ra nó trong ba công thức vật lí, rồi viết lại từng công thức để nó không còn xảy ra.

## Sai số tương đối của một hiệu

Cho hai số dương $x$ và $y$, với $x \ne y$, được lưu dưới dạng $\hat x = x(1 + \delta_x)$ và $\hat y = y(1 + \delta_y)$. Các sai số $\delta_x$ và $\delta_y$ có thể đến từ việc làm tròn, từ các bước trước hoặc từ một phép đo. Lấy hiệu, rồi chia sai số cho hiệu chính xác:
$$ \frac{(\hat x - \hat y) - (x - y)}{x - y} = \frac{x\,\delta_x - y\,\delta_y}{x - y} . $$ {#eq:flt-diff}
Đây là một đẳng thức đại số chính xác. Bất đẳng thức tam giác chặn độ lớn của nó:
$$ \left\lvert \frac{(\hat x - \hat y) - (x - y)}{x - y} \right\rvert \le \kappa \max(\lvert \delta_x \rvert, \lvert \delta_y \rvert) , \qquad \kappa = \frac{\lvert x \rvert + \lvert y \rvert}{\lvert x - y \rvert} . $$ {#eq:flt-kappa}
Cận này đúng với mọi dấu của $x$ và $y$, miễn là $x \ne y$. Thừa số $\kappa$ là số điều kiện của phép trừ. Khi $x$ và $y$ trái dấu, nó bằng 1 và không có gì bị mất. Với hai số trùng nhau ở $k$ chữ số đầu, nó vào khoảng $2 \times 10^{k}$. Vậy $k$ trong 16 chữ số đã mất.

Các sai số gộp lại thế nào còn tùy chúng liên hệ với nhau ra sao. Nếu $\delta_x$ và $\delta_y$ độc lập, mỗi cái có độ bất định chuẩn $u$, thì @eq:flt-diff và @eq:prp-law cho độ bất định tương đối $u \sqrt{x^2 + y^2}/\lvert x - y \rvert$. Với hai số gần nhau, giá trị này xấp xỉ $\kappa u/\sqrt2$. Nếu chúng tương quan, số hạng hiệp phương sai của @eq:cov-sum-difference xuất hiện. Trường hợp cực đoan là $\delta_x = \delta_y$, chẳng hạn khi cả hai số mang cùng một hệ số hiệu chuẩn. Khi đó @eq:flt-diff cho sai số tương đối đúng bằng $\delta_x$. Sai số chung bị triệt tiêu cùng các chữ số, nên không mất gì cả. Sai số làm tròn của các phép tính riêng rẽ ứng với trường hợp độc lập.

Bản thân phép trừ không có lỗi. Nếu $y/2 \le x \le 2y$, hiệu chính xác của hai số dấu phẩy động $x$ và $y$ cũng là một số dấu phẩy động. Máy tính trả về nó không sai chút nào. Đó là bổ đề Sterbenz [@higham2002]. Lượng mất mát trong @eq:flt-kappa hoàn toàn đến từ các sai số mà $x$ và $y$ mang theo. Phép trừ chỉ đẩy chúng từ chữ số thứ mười sáu lên hàng đầu.

## Một trừ côsin

Biểu thức $1 - \cos x$ có mặt trong thế năng của con lắc, $mgL(1 - \cos\theta)$, và trong sự tán xạ ánh sáng. Với $x$ nhỏ, côsin gần bằng 1 và hiệu vào khoảng $x^2/2$. Giả sử thư viện trả về côsin được làm tròn đúng, sai không quá nửa khoảng cách. Khoảng cách ngay dưới 1 là $\epsilon_\mathrm{m}/2$. Vậy $1 - \cos x$ mang sai số tuyệt đối tới $\epsilon_\mathrm{m}/4$, và sai số tương đối của nó có thể lên tới
$$ \frac{\epsilon_\mathrm{m}/4}{x^2/2} = \frac{\epsilon_\mathrm{m}}{2x^2} . $$ {#eq:flt-cos-error}
Giá trị này bằng 1 tại $x = 1{,}05 \times 10^{-8}$. Dưới mức đó, côsin thật nằm cách 1 chưa tới nửa khoảng cách, và máy tính trả về đúng 1. Đồng nhất thức $1 - \cos x = 2\sin^2(x/2)$ không có phép trừ nào. Mỗi bước trong bốn bước của nó thêm một sai số cỡ một lần làm tròn. Không bước nào khuếch đại sai số, nên kết quả giữ được gần như mọi chữ số:

```go file=examples/F5/floats/cancel.go region=onecos
// OneMinusCos returns 1 - cos x as it is written. For small x the two
// terms are close, and the difference keeps few correct digits.
func OneMinusCos(x float64) float64 {
    return 1 - math.Cos(x)
}

// OneMinusCosHalf returns the same number as 2 sin^2(x/2), which has
// no subtraction.
func OneMinusCosHalf(x float64) float64 {
    s := math.Sin(x / 2)
    return 2 * s * s
}
```

Ví dụ in cả hai dạng với ba giá trị của $x$. Các giá trị chính xác, tới số chữ số được in, là $5{,}0000000000 \times 10^{-11}$, $5 \times 10^{-15}$ và $5 \times 10^{-17}$:

```go file=examples/F5/floats/cancel_test.go region=onecosexample
func Example_oneMinusCos() {
    for _, x := range []float64{1e-5, 1e-7, 1e-8} {
        fmt.Printf("%g %.10e %.10e\n", x, OneMinusCos(x), OneMinusCosHalf(x))
    }
    // Output:
    // 1e-05 5.0000004137e-11 5.0000000000e-11
    // 1e-07 4.9960036108e-15 5.0000000000e-15
    // 1e-08 0.0000000000e+00 5.0000000000e-17
}
```

Tại $x = 10^{-5}$, dạng viết trực tiếp còn bảy chữ số đúng, tại $10^{-7}$ còn ba, và tại $10^{-8}$ không còn chữ số nào. @fig:flt-cosine so cả hai dạng với $1 - \cos x$ tính bằng chuỗi tới 45 chữ số, cho $x$ từ $10^{-9}$ đến 1. Dạng nửa góc luôn sai không quá $1{,}18\,\epsilon_\mathrm{m}$.

::: figure fig:flt-cosine {fig=f5-02-cosine width=1}
Sai số tương đối của $1 - \cos x$ tính bằng `float64`, theo $x$, trên các trục lôgarit. Chấm đặc: dạng viết trực tiếp. Chấm rỗng: $2\sin^2(x/2)$. Đường nét đứt là ước lượng $\epsilon_\mathrm{m}/(2x^2)$ của @eq:flt-cos-error. Dưới $x = 1{,}05 \times 10^{-8}$, côsin tính được bằng 1 và dạng viết trực tiếp cho 0, sai 100 phần trăm. Dạng nửa góc sai không quá $1{,}2\,\epsilon_\mathrm{m}$.
:::

::: example ex:flt-quadratic (Nghiệm nhỏ của một phương trình bậc hai)
Tìm cả hai nghiệm của $x^2 - 10^8 x + 1 = 0$ bằng `float64`.

*Công thức ở trường phổ thông.* Với $a = 1$, $b = -10^8$ và $c = 1$, hai nghiệm là $(10^8 \pm d)/2$, trong đó $d = \sqrt{10^{16} - 4}$. Nghiệm lớn bằng $10^8$ tới 16 chữ số. Nghiệm nhỏ là $(10^8 - d)/2$, hiệu của hai số trùng nhau ở 16 chữ số.

*Máy tính làm gì.* Trên $2^{53}$, khoảng cách của `float64` là 2, nên $10^{16} - 4$ được lưu chính xác. Căn của nó là $10^8 - 2 \times 10^{-8}$ tới rất nhiều chữ số. Giữa $2^{26}$ và $2^{27}$, khoảng cách là $2^{-26} = 1{,}49 \times 10^{-8}$, nên số dấu phẩy động gần nhất là $d = 10^8 - 2^{-26}$. Việc làm tròn dời $d$ đi $0{,}5 \times 10^{-8}$, một sai số tương đối chỉ $5 \times 10^{-17}$. Sau đó $10^8 - d$ được tính chính xác, theo bổ đề Sterbenz, và nghiệm nhỏ ra $2^{-27} = 7{,}45 \times 10^{-9}$. Nghiệm thật là $1{,}0000000000000000 \times 10^{-8}$, nên sai số là $-25{,}5$ phần trăm:

```go file=examples/F5/floats/cancel_test.go region=rootsexample
func ExampleRoots() {
    fmt.Println(RootsSchool(1, -1e8, 1))
    fmt.Println(Roots(1, -1e8, 1))
    // Output:
    // 1e+08 7.450580596923828e-09
    // 1e+08 1e-08
}
```

*Cách chữa.* Tích hai nghiệm bằng $c/a$. Vậy ta lấy nghiệm không cần phép trừ, tức nghiệm mà $-b$ và $\pm d$ cùng dấu, rồi suy ra nghiệm kia từ tích:
$$ q = -\tfrac12 \left( b + \operatorname{sign}(b) \sqrt{b^2 - 4ac} \right) , \qquad x_1 = \frac{q}{a} , \qquad x_2 = \frac{c}{q} . $$ {#eq:flt-roots}
Công thức đúng khi $a \ne 0$, $c \ne 0$ và $b^2 > 4ac$, và cho hai nghiệm không theo thứ tự cố định nào. Hàm `Roots` của `examples/F5/floats` làm đúng như vậy. Ở đây $q = (10^8 + d)/2$ là tổng của hai số dương, đủ độ chính xác, và $x_2 = 1/q = 1{,}0 \times 10^{-8}$ tới cả 16 chữ số:

```go file=examples/F5/floats/cancel.go region=roots
// RootsSchool returns the roots of a x^2 + b x + c by the formula of
// school, (-b ± sqrt(b^2 - 4ac)) / 2a, for b^2 > 4ac.
func RootsSchool(a, b, c float64) (x1, x2 float64) {
    d := math.Sqrt(b*b - 4*a*c)
    return (-b + d) / (2 * a), (-b - d) / (2 * a)
}

// Roots returns the same roots for b^2 > 4ac, a != 0 and c != 0. The
// larger root comes from a sum of two terms of one sign, and the
// smaller from the product of the roots, x1 x2 = c/a.
func Roots(a, b, c float64) (large, small float64) {
    q := -(b + math.Copysign(math.Sqrt(b*b-4*a*c), b)) / 2
    return q / a, c / q
}
```

*Độ lớn của lượng mất mát.* Xét $x^2 - Bx + 1$ với $B$ lớn. Khi đó $d$ mang sai số cỡ $\epsilon_\mathrm{m} B/2$ từ các lần làm tròn, còn nghiệm nhỏ vào khoảng $1/B$. Khi đó sai số tương đối của công thức phổ thông có bậc $(\epsilon_\mathrm{m} B/2)/(2/B) = \epsilon_\mathrm{m} B^2/4$. @fig:flt-quadratic vẽ nó cho $B$ từ 10 đến $10^{10}$. Tại $B = 10^4$ còn tám hoặc chín chữ số. Từ khoảng $B = 1{,}35 \times 10^8$ trở đi, nghiệm nhỏ ra bằng 0. Dạng của @eq:flt-roots sai không quá $0{,}73\,\epsilon_\mathrm{m}$.
:::

::: figure fig:flt-quadratic {fig=f5-02-quadratic width=1}
Sai số tương đối của nghiệm nhỏ của $x^2 - Bx + 1 = 0$ tính bằng `float64`, theo $B$, trên các trục lôgarit, so với nghiệm tính tới 50 chữ số. Chấm đặc: công thức phổ thông. Chấm rỗng: nghiệm suy từ tích, @eq:flt-roots, tại những chỗ sai số của nó khác 0. Đường nét đứt là ước lượng $\epsilon_\mathrm{m} B^2/4$. Từ khoảng $B = 1{,}35 \times 10^8$ trở đi, công thức phổ thông cho 0.
:::

## Hiệu của hai năng lượng

Thế năng hấp dẫn của một kilôgam ở khoảng cách $r$ tới tâm Trái Đất là $-GM/r$. Nâng nó lên một độ cao $h$ từ mặt đất, nơi bán kính là $R$, thì nó nhận thêm
$$ \Delta U = \frac{GM}{R} - \frac{GM}{R + h} = \frac{GM\, h}{R\,(R + h)} . $$ {#eq:flt-climb}
Trong số học chính xác, hai dạng bằng nhau. Với $GM = 3{,}986004418 \times 10^{14}$ m³/s² và $R = 6{,}371 \times 10^6$ m, mỗi số hạng của dạng thứ nhất bằng $6{,}26 \times 10^7$ J/kg. Với $h = 1$ m, hiệu của chúng là 9,82 J/kg, và @eq:flt-kappa cho $\kappa = 2R/h = 1{,}27 \times 10^7$. Nếu mỗi số hạng được làm tròn một lần, cận của sai số tương đối là $\kappa \epsilon_\mathrm{m}/2 = 1{,}4 \times 10^{-9}$, tức là còn tám hoặc chín chữ số. Với $h = 1$ mm, cận tăng lên $1{,}4 \times 10^{-6}$, và với $h = 1$ µm là $1{,}4 \times 10^{-3}$. Ví dụ in cả hai dạng:

```go file=examples/F5/floats/cancel_test.go region=climbexample
func Example_climb() {
    gm, r := 3.986004418e14, 6.371e6 // m^3/s^2 and m, for the Earth
    for _, h := range []float64{1, 1e-3, 1e-6} {
        fmt.Printf("%g %.10g %.10g\n", h, ClimbDiff(gm, r, h), Climb(gm, r, h))
    }
    // Output:
    // 1 9.820248947 9.820248946
    // 0.001 0.009820252657 0.009820250486
    // 1e-06 9.819865227e-06 9.820250487e-06
}
```

Hiệu lệch $9{,}0 \times 10^{-11}$ giá trị của nó tại 1 m, $2{,}2 \times 10^{-7}$ tại 1 mm và $3{,}9 \times 10^{-5}$ tại 1 µm. Mỗi sai số đều nằm trong cận của nó. Dạng thứ hai không trừ hai số gần nhau. Khi $h$ nhỏ dần, giá trị của nó trên mỗi mét tiến tới $GM/R^2 = 9{,}820250487$ m/s², đúng như phải thế.

Bài học này không chỉ dành cho Trái Đất. Khi mô hình cần một thay đổi nhỏ của một đại lượng lớn, hãy tính thay đổi đó từ đại lượng nhỏ gây ra nó, như $h$ ở đây. Đừng tính hai giá trị lớn rồi trừ cho nhau. Điều này cũng đúng với vận tốc tính từ hai vị trí gần nhau và năng lượng liên kết tính từ hai khối lượng. Độ tăng nhiệt độ tính từ hai lần đọc nhiệt kế cũng vậy. Nếu các đầu vào là số đo, sai số của chúng bị khuếch đại bởi cùng thừa số $\kappa$, trừ khi một phần chung của chúng triệt tiêu nhau.

::: check chk:flt-cancellation
1. Hai số trùng nhau ở 10 chữ số thập phân đầu, và mỗi số có sai số tương đối $10^{-16}$. Hiệu của chúng có thể có bao nhiêu chữ số đúng?
2. Với giá trị nào trong hai giá trị $x = 10^{-3}$ và $x = 10^{-7}$ thì $1 - \cos x$ viết trực tiếp còn giữ hơn một nửa số chữ số? Dùng @eq:flt-cos-error.
3. Cho nghiệm nhỏ của $x^2 - 10^6 x + 1 = 0$ theo @eq:flt-roots, tới ba chữ số.
4. Vì sao sai số hiệu chuẩn chung của hai lần đọc không lớn lên khi lấy hiệu của chúng?
:::
