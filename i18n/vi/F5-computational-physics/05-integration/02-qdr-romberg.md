---
title: Phương pháp Romberg
source: content/F5-computational-physics/05-integration/02-qdr-romberg.md
source_hash: "9928692b"
translator: agent
reviewed_by: ""
---

Đôi khi mỗi giá trị của hàm dưới dấu tích phân đòi một phép tính dài, chẳng hạn một lần chạy mô phỏng hay một lần giải phương trình. Khi đó số giá trị cần tính quan trọng hơn mọi thứ khác. Quy tắc hình thang với 32 khoảng dùng 33 giá trị và cho tích phân của hàm sin ở @ex:qdr-sine đúng tới ba chữ số. Cũng 33 giá trị ấy có thể cho mười hai chữ số. Công cụ là ngoại suy Richardson (@sec:drv-richardson), áp dụng cho quy tắc hình thang.

## Sai số theo các lũy thừa chẵn

@eq:qdr-two-step giả thiết rằng sai số của $T(h)$ là $C h^2$. Thực tế còn nhiều hơn thế. Giả sử $f$ có các đạo hàm liên tục tới cấp $2k + 2$ trên $[a; b]$. Khi đó sai số của quy tắc hình thang là một chuỗi theo các lũy thừa chẵn của $h$:

$$ T(h) = I + c_1 h^2 + c_2 h^4 + \dots + c_k h^{2k} + O(h^{2k+2}). $$ {#eq:qdr-euler-maclaurin}

Đây là *công thức Euler-Maclaurin*, được chứng minh trong math3:C1. Các hằng số chỉ phụ thuộc vào $f$ tại hai đầu đoạn:

$$ c_1 = \frac{f'(b) - f'(a)}{12}, \qquad c_2 = -\frac{f'''(b) - f'''(a)}{720}. $$

Các hằng số tiếp theo có cùng dạng, với các đạo hàm cấp lẻ cao hơn. Chúng không phụ thuộc vào $h$, và phương pháp chỉ cần có vậy. Với hàm sin trên $[0; \pi]$, ta có $f'(\pi) - f'(0) = -2$, nên $c_1 = -1/6$. Với $h = \pi/4$, $c_1 h^2 = -0{,}1028$, đúng là dự đoán ở @ex:qdr-sine.

## Quy tắc Simpson là một phép ngoại suy

Viết @eq:qdr-euler-maclaurin cho hai bước $h$ và $h/2$. Nhân đẳng thức thứ hai với 4 rồi trừ đi đẳng thức thứ nhất. Các số hạng chứa $c_1$ triệt tiêu, và còn lại $3I$, với sai số bậc $h^4$. Chia cho 3:

$$ \frac{4\,T(h/2) - T(h)}{3} = I - \frac14 c_2 h^4 + O(h^6). $$ {#eq:qdr-richardson}

Vế trái là $T(h/2)$ trừ đi ước lượng sai số của @eq:qdr-two-step. Nó cũng là một quy tắc riêng. Viết $k = h/2$ cho bước nhỏ. Khi đó $T(h/2) = k(\tfrac12 f_0 + f_1 + f_2 + \dots + \tfrac12 f_n)$ và $T(h) = 2k(\tfrac12 f_0 + f_2 + f_4 + \dots + \tfrac12 f_n)$. Trong $4T(h/2) - T(h)$, một giá trị có chỉ số lẻ giữ trọng số $4k$. Một giá trị có chỉ số chẵn nằm bên trong đoạn nhận $4k - 4k/2 = 2k$, còn mỗi giá trị ở hai đầu nhận $k$. Chia cho 3, ta được đúng @eq:qdr-simpson với bước $k$.

Vậy quy tắc Simpson là một bước ngoại suy Richardson của quy tắc hình thang. Đó là lí do sai số của nó có bậc 4.

## Bảng Romberg

Bước này có thể lặp lại, như ở @sec:drv-richardson. Gọi $T_{i,0}$ là quy tắc hình thang với $2^i$ khoảng. Mỗi cột tiếp theo khử lũy thừa chẵn kế tiếp của $h$:

$$ T_{i,j} = T_{i,j-1} + \frac{T_{i,j-1} - T_{i-1,j-1}}{4^j - 1}, \qquad 1 \le j \le i. $$ {#eq:qdr-romberg}

Cột 1 là quy tắc Simpson. Phần tử $T_{i,j}$ có sai số bậc $h^{2j+2}$, miễn là $f$ có các đạo hàm mà @eq:qdr-euler-maclaurin cần. Đây là *bảng Romberg*, mang tên Werner Romberg, người đề xuất nó năm 1955 [@davis1984]. Mỗi hàng của quy tắc hình thang dùng lại các giá trị của hàng trên và chỉ thêm các trung điểm mới. Trong Go:

```go file=examples/F5/quad/quad.go region=romberg
// Romberg returns the first rows of Romberg's table. Row i starts with the
// trapezoid rule with 2^i panels; the entry j of the row removes the term in
// h^(2j) of the error: T[i][j] = T[i][j-1] + (T[i][j-1] - T[i-1][j-1])/(4^j - 1).
// Each row reuses the values of the row above and adds only the new midpoints.
func Romberg(f func(float64) float64, a, b float64, rows int) [][]float64 {
    t := make([][]float64, rows)
    h := b - a
    t[0] = []float64{h * (f(a) + f(b)) / 2}
    for i := 1; i < rows; i++ {
        h /= 2
        s := 0.0
        for k := 1; k < 1<<i; k += 2 {
            s += f(a + float64(k)*h)
        }
        t[i] = make([]float64, i+1)
        t[i][0] = t[i-1][0]/2 + h*s
        p := 1.0
        for j := 1; j <= i; j++ {
            p *= 4
            t[i][j] = t[i][j-1] + (t[i][j-1]-t[i-1][j-1])/(p-1)
        }
    }
    return t
}
```

Phép thử dựng sáu hàng cho hàm sin trên $[0; \pi]$:

```go file=examples/F5/quad/quad_test.go region=rombergexample
func ExampleRomberg() {
    for i, row := range Romberg(math.Sin, 0, math.Pi, 6) {
        fmt.Printf("%2d", 1<<i)
        for _, v := range row {
            fmt.Printf("  %.10f", v)
        }
        fmt.Println()
    }
    // Output:
    //  1  0.0000000000
    //  2  1.5707963268  2.0943951024
    //  4  1.8961188979  2.0045597550  1.9985707318
    //  8  1.9742316019  2.0002691699  1.9999831309  2.0000055500
    // 16  1.9935703438  2.0000165910  1.9999997525  2.0000000163  1.9999999946
    // 32  1.9983933610  2.0000010334  1.9999999962  2.0000000001  2.0000000000  2.0000000000
}
```

Cột đầu tiên nhích dần về 2. Với 32 khoảng, sai số của nó là $-1{,}6 \times 10^{-3}$. Đường chéo tới đích nhanh hơn nhiều: phần tử cuối cùng khớp với 2 ở cả mười chữ số thập phân được in. Cả bảng chỉ dùng 33 giá trị của hàm sin, chính là các giá trị của hàng cuối. Quy tắc Simpson với cùng các giá trị ấy có sai số $1{,}0 \times 10^{-6}$.

Bảng cần các lũy thừa chẵn của @eq:qdr-euler-maclaurin. Với $\sqrt{x}$ trên $[0; 1]$, sai số chứa lũy thừa $h^{3/2}$, và phép ngoại suy khử những lũy thừa không hề có mặt. Khi đó các cột của nó cải thiện rất ít so với cột đầu (@exr:qdr-root).

## Hàm tuần hoàn

Một lưỡng cực có mômen $p$ có thể quay trong một mặt phẳng, trong điện trường $E$. Gọi $\theta$ là góc giữa lưỡng cực và trường. Ở cân bằng nhiệt, thừa số Boltzmann $e^{\beta pE\cos\theta}$ làm trọng số cho mỗi góc, trong đó $1/\beta$ bằng $k_\mathrm{B}$ nhân với nhiệt độ. Mọi giá trị trung bình của lưỡng cực đều cần tích phân của thừa số đó trên một vòng quay. Với $\beta pE = 1$, tích phân ấy là

$$ Z = \int_0^{2\pi} e^{\cos\theta}\,\mathrm{d}\theta = 2\pi I_0(1) = 7.954926521, $$

trong đó $I_0$ là một hàm Bessel biến dạng. Hàm dưới dấu tích phân có chu kì $2\pi$, đúng bằng độ dài của đoạn.

Bây giờ hãy xem các hằng số của @eq:qdr-euler-maclaurin. Mỗi hằng số là hiệu của một đạo hàm tại hai đầu đoạn. Với một hàm trơn có chu kì bằng độ dài của đoạn, mọi hiệu như thế đều bằng 0. Vậy mọi số hạng của chuỗi đều triệt tiêu, và sai số của quy tắc hình thang giảm nhanh hơn mọi lũy thừa của $h$. Với một hàm tuần hoàn giải tích, sai số giảm theo cấp số nhân: mỗi khoảng thêm vào chia nó cho một thừa số gần như không đổi [@trefethen2014]. Phép thử so sánh hai quy tắc trên $Z$:

```go file=examples/F5/quad/quad_test.go region=periodicexample
func ExampleTrapezoid_periodic() {
    f := func(x float64) float64 { return math.Exp(math.Cos(x)) }
    exact := 7.954926521012845 // 2π I_0(1)
    for _, n := range []int{4, 8, 12, 16} {
        fmt.Printf("%2d panels: trapezoid %10.3e, Simpson %10.3e\n", n,
            Trapezoid(f, 0, 2*math.Pi, n)-exact, Simpson(f, 0, 2*math.Pi, n)-exact)
    }
    // Output:
    //  4 panels: trapezoid  3.440e-02, Simpson -5.343e-01
    //  8 panels: trapezoid  1.252e-06, Simpson -1.146e-02
    // 12 panels: trapezoid  6.529e-12, Simpson -9.420e-05
    // 16 panels: trapezoid -8.882e-16, Simpson -4.172e-07
}
```

Với 4 khoảng, sai số hình thang là $3{,}4 \times 10^{-2}$. Với 8 khoảng, nó là $1{,}3 \times 10^{-6}$, và với 16 khoảng, nó chỉ còn là sai số làm tròn. Quy tắc Simpson kém hơn ở mọi hàng. Theo @eq:qdr-richardson, nó bằng $(4T(h/2) - T(h))/3$, mà $T(h)$ kém hơn $T(h/2)$ rất nhiều. Phép ngoại suy giả thiết một sai số theo $h^2$ vốn không có, và nó trộn vào sai số lớn hơn của $T(h)$. Với 8 khoảng, $(4 \times 1{,}25 \times 10^{-6} - 3{,}44 \times 10^{-2})/3 = -0{,}0115$, đúng là sai số Simpson trong bảng.

Vậy với một hàm dưới dấu tích phân trơn và tuần hoàn, lấy trên trọn một chu kì, hãy dùng quy tắc hình thang và không dùng gì khác. Các giá trị trung bình trên một quỹ đạo, trên một chu kì dao động, hay trên mọi hướng trong một mặt phẳng đều thuộc loại này. @sec:qdr-singular tìm thêm một trường hợp nữa ở con lắc.

::: check chk:qdr-romberg
1. Với $\int_0^\pi \sin x\,\mathrm{d}x$, quy tắc hình thang cho 1,896119 với 4 khoảng và 1,974232 với 8 khoảng. Tính $T_{3,1}$ theo @eq:qdr-romberg, rồi so sánh với bảng.
2. Vì sao phần tử $T_{1,1}$ của bảng Romberg đúng chính xác với mọi đa thức bậc ba?
3. Quy tắc hình thang cho $\int_0^{2\pi} \cos^2\theta\,\mathrm{d}\theta$ với 4 khoảng dùng các giá trị tại 0, $\pi/2$, $\pi$, $3\pi/2$ và $2\pi$. Hãy tính nó, rồi so sánh với giá trị chính xác $\pi$.
:::
