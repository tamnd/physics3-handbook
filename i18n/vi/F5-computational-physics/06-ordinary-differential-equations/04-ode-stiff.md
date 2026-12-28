---
title: Phương trình cứng
source: content/F5-computational-physics/06-ordinary-differential-equations/04-ode-stiff.md
source_hash: "781650f3"
translator: agent
reviewed_by: ""
---

Khí radon thấm từ lòng đất vào nhà, và các sản phẩm phân rã của nó bám vào bụi. Hai trong số đó nối tiếp nhau rất sát. Bismut-214 phân rã với chu kì bán rã 19,9 phút thành poloni-214. Poloni-214 lại phân rã với chu kì bán rã chỉ 163,47 μs [@kondev2021]. Một chương trình theo dõi sự phân rã của radon phải mang theo cả hai. Thang thời gian của chúng chênh nhau khoảng bảy triệu lần. Mục này cho thấy khoảng cách ấy gây ra điều gì cho các phương pháp của chương, và một kiểu bước khác tránh được rắc rối ra sao.

## Hai tốc độ cách xa nhau

Gọi $N_\mathrm{Bi}$ và $N_\mathrm{Po}$ là số nguyên tử của hai loại, tính theo phần của số nguyên tử bismut lúc đầu. Mỗi loại phân rã với hằng số phân rã $\lambda = \ln 2/t_{1/2}$. Mỗi lần một hạt nhân bismut phân rã thì sinh ra một nguyên tử poloni:

$$ N_\mathrm{Bi}' = -\lambda_\mathrm{Bi} N_\mathrm{Bi}, \qquad N_\mathrm{Po}' = \lambda_\mathrm{Bi} N_\mathrm{Bi} - \lambda_\mathrm{Po} N_\mathrm{Po}. $$ {#eq:ode-bipo}

Các hằng số phân rã là $\lambda_\mathrm{Bi} = \ln 2/(1194\ \mathrm{s}) = 5{,}8053 \times 10^{-4}\ \mathrm{s^{-1}}$ và $\lambda_\mathrm{Po} = \ln 2/(163{,}47\ \mu\mathrm{s}) = 4240{,}2\ \mathrm{s^{-1}}$. Tỉ số của chúng là $7{,}30 \times 10^6$.

Xuất phát từ bismut tinh khiết, $N_\mathrm{Bi} = 1$ và $N_\mathrm{Po} = 0$. Nghiệm đúng là

$$ N_\mathrm{Bi} = e^{-\lambda_\mathrm{Bi} t}, \qquad N_\mathrm{Po} = \frac{\lambda_\mathrm{Bi}}{\lambda_\mathrm{Po} - \lambda_\mathrm{Bi}}\bigl(e^{-\lambda_\mathrm{Bi} t} - e^{-\lambda_\mathrm{Po} t}\bigr), $$ {#eq:ode-bipo-exact}

điều mà phép thế vào @eq:ode-bipo xác nhận. Hàm mũ thứ hai bằng $e^{-4{,}24} = 0{,}014$ sau 1 ms, và nhỏ hơn $10^{-9}$ sau 5 ms. Từ đó trở đi, poloni đi theo bismut với một tỉ số cố định

$$ \frac{N_\mathrm{Po}}{N_\mathrm{Bi}} = \frac{\lambda_\mathrm{Bi}}{\lambda_\mathrm{Po} - \lambda_\mathrm{Bi}} = 1.3691 \times 10^{-7}. $$ {#eq:ode-bipo-ratio}

Khi đó poloni phân rã nhanh đúng bằng tốc độ nó được tạo ra. Cả nghiệm thay đổi theo thang thời gian của bismut, $1/\lambda_\mathrm{Bi} = 1723$ s. Một bước dài vài giây đã đủ để bám sát nó.

## Phương pháp Euler thất bại

Dùng phương pháp Euler @eq:ode-euler với bước $h$. Bước cho poloni là

$$ N_{\mathrm{Po},n+1} = (1 - h\lambda_\mathrm{Po}) N_{\mathrm{Po},n} + h\lambda_\mathrm{Bi} N_{\mathrm{Bi},n}. $$

Qua vài bước, lượng bismut gần như không đổi. Gọi $P$ là giá trị của poloni mà một bước giữ nguyên. Nó thoả mãn $P = (1 - h\lambda_\mathrm{Po})P + h\lambda_\mathrm{Bi} N_\mathrm{Bi}$, nên $P = \lambda_\mathrm{Bi} N_\mathrm{Bi}/\lambda_\mathrm{Po}$. Giá trị này khớp với tỉ số @eq:ode-bipo-ratio tới $1{,}4 \times 10^{-7}$ của chính nó. Lấy bước trừ đi phương trình của $P$:

$$ N_{\mathrm{Po},n+1} - P = (1 - h\lambda_\mathrm{Po})(N_{\mathrm{Po},n} - P). $$ {#eq:ode-euler-factor}

Mỗi bước nhân khoảng cách tới $P$ với thừa số $1 - h\lambda_\mathrm{Po}$. Nếu thừa số nằm giữa $-1$ và 1 thì khoảng cách co lại, và poloni tính được dừng ở $P$. Nếu thừa số nhỏ hơn $-1$ thì khoảng cách đổi dấu sau mỗi bước và lớn dần. Vì vậy phương pháp Euler cần

$$ h \le \frac{2}{\lambda_\mathrm{Po}} = 4.7167 \times 10^{-4}\ \mathrm{s}. $$ {#eq:ode-euler-limit}

Hàm kiểm thử chạy 200 bước với bốn độ dài bước gần giới hạn:

```go file=examples/F5/rk4/rk4_test.go region=stiffeuler
func ExampleEuler_stiff() {
    l1, l2 := math.Ln2/(19.9*60), math.Ln2/163.47e-6
    f := func(t float64, y, dy []float64) {
        dy[0] = -l1 * y[0]
        dy[1] = l1*y[0] - l2*y[1]
    }
    fmt.Printf("rates %.4e and %.4e per s, limit 2/rate = %.4e s\n", l1, l2, 2/l2)
    for _, h := range []float64{0.40e-3, 0.46e-3, 0.48e-3, 0.60e-3} {
        y := Fixed(Euler, f, 0, []float64{1, 0}, h, 200)
        fmt.Printf("h = %.2f ms: 1 - h rate = %6.3f, Po after 200 steps %10.3e\n", 1000*h, 1-h*l2, y[1])
    }
    // Output:
    // rates 5.8053e-04 and 4.2402e+03 per s, limit 2/rate = 4.7167e-04 s
    // h = 0.40 ms: 1 - h rate = -0.696, Po after 200 steps  1.369e-07
    // h = 0.46 ms: 1 - h rate = -0.950, Po after 200 steps  1.369e-07
    // h = 0.48 ms: 1 - h rate = -1.035, Po after 200 steps -1.410e-04
    // h = 0.60 ms: 1 - h rate = -1.544, Po after 200 steps -7.464e+30
}
```

Với 0,46 ms thừa số là $-0{,}950$, và poloni dừng ở $1{,}369 \times 10^{-7}$. Với 0,48 ms thừa số là $-1{,}035$. Sau 200 bước poloni bằng $-1{,}4 \times 10^{-4}$: một số nguyên tử âm, lớn gấp nghìn lần giá trị đúng. Với 0,60 ms nó lên tới $-7{,}5 \times 10^{30}$. @fig:ode-stiff (a) vẽ 60 bước đầu của hai lượt chạy ở giữa.

::: figure fig:ode-stiff {fig=f5-06-stiff width=1}
Bismut-214 phân rã thành poloni-214, @eq:ode-bipo, với chu kì bán rã 19,9 phút và 163,47 μs. (a) Phương pháp Euler xuất phát từ bismut tinh khiết: lượng poloni chia cho giá trị dừng $P$ của nó, sau mỗi bước trong 60 bước đầu. Với bước 0,46 ms các dao động tắt dần, với 0,48 ms chúng lớn dần. (b) Bismut trong một giờ: đường cong chính xác, và bước Euler ẩn với sáu bước 600 s. Mỗi bước dài gấp 1,27 triệu lần giới hạn của phương pháp Euler.
:::

Giới hạn này không liên quan gì tới độ chính xác. Sau 5 ms, hàm mũ nhanh đã biến mất khỏi nghiệm đúng. Vậy mà nó vẫn quyết định bước của phương pháp Euler suốt cả lượt chạy.

::: example ex:ode-stiff-limit (Bao nhiêu bước cho một giờ?)
Theo dõi sự phân rã @eq:ode-bipo trong một giờ, bằng phương pháp Euler và bằng RK4.

Hệ là tuyến tính. Ma trận của nó là ma trận tam giác, nên các trị riêng là các phần tử trên đường chéo, $-\lambda_\mathrm{Bi}$ và $-\lambda_\mathrm{Po}$. Một bước Runge-Kutta xử lí mỗi mode như phương trình $y' = \lambda y$ với $\lambda$ riêng của nó. Bước ấy nhân mỗi mode với hệ số $R(h\lambda)$ của mode đó, và cả hai hệ số đều phải nằm trong $[-1; 1]$. Mode nhanh hơn quyết định giới hạn.

Với phương pháp Euler, $R(z) = 1 + z$. Theo @eq:ode-euler-limit, bước dài nhất là $4{,}7167 \times 10^{-4}$ s, nên một giờ cần

$$ \frac{3600\ \mathrm{s}}{4.7167 \times 10^{-4}\ \mathrm{s}} = 7.63 \times 10^6\ \text{steps}. $$

Với RK4, $R(z)$ là đa thức @eq:ode-rk4-linear. Trên trục thực, $|R(z)| \le 1$ khi $-2{,}785 \le z \le 0$ (@exr:ode-rk4-stability). Vậy $h \le 2{,}785/\lambda_\mathrm{Po} = 6{,}57 \times 10^{-4}$ s. Một giờ cần $5{,}48 \times 10^6$ bước, mỗi bước bốn độ dốc.

Nếu chỉ xét độ chính xác thì bước có thể dài hơn nhiều. Bismut thay đổi theo thang 1723 s. Với nó, $z = -60 \times 5{,}8053 \times 10^{-4} = -0{,}0348$ khi $h = 60$ s. Khi đó mỗi bước RK4 lệch khoảng $|z|^5/120 = 4{,}3 \times 10^{-10}$ của nghiệm, và 60 bước lệch khoảng $3 \times 10^{-8}$. Mode nhanh buộc RK4 phải đi số bước nhiều gấp 90 000 lần.
:::

## Miền ổn định

Với $y' = \lambda y$ và $\lambda$ phức, một phương pháp Runge-Kutta nhân $y_n$ với hệ số $R(z)$, trong đó $z = h\lambda$. Tập các $z$ có $|R(z)| \le 1$ là *miền ổn định* của phương pháp. Với phương pháp Euler, đó là hình tròn bán kính 1 tâm $z = -1$. Với RK4, miền này rộng hơn. Nó vươn tới $-2{,}785$ trên trục thực và tới $\pm 2\sqrt{2}$ trên trục ảo (@exr:ode-rk4-stability).

Mọi phương pháp Runge-Kutta hiện đều có $R(z)$ là một đa thức. Mỗi độ dốc bằng $\lambda$ nhân một đa thức của $z$ nhân $y_n$, như với RK4 ở @sec:ode-runge-kutta. Một đa thức tăng không giới hạn khi $|z|$ tăng. Vì thế miền ổn định của mọi phương pháp hiện đều bị chặn, và một quá trình phân rã đủ nhanh luôn giới hạn bước của nó.

Một phương trình là *cứng* khi tính ổn định, chứ không phải độ chính xác, quyết định bước của một phương pháp hiện. Một hệ cứng có một mode nhanh tắt đi, và một mode chậm mà chương trình phải bám theo. Cái tên này do Charles Curtiss và Joseph Hirschfelder đặt năm 1952, khi họ gặp những phương trình như vậy trong động học hoá học [@curtiss1952]. Mạng các phản ứng hoá học, chuỗi phân rã và phương trình truyền nhiệt trên một lưới mịn đều là những hệ cứng.

## Bước Euler ẩn

Lấy độ dốc ở cuối bước thay cho ở đầu bước:

$$ \mathbf{y}_{n+1} = \mathbf{y}_n + h\,\mathbf{f}(t_{n+1}, \mathbf{y}_{n+1}). $$ {#eq:ode-implicit}

Trạng thái mới xuất hiện ở cả hai vế. Phương pháp này là *ẩn*: mỗi bước phải giải một phương trình để tìm $\mathbf{y}_{n+1}$. Với $y' = \lambda y$, phương trình đó là $y_{n+1} = y_n + z y_{n+1}$. Giải ra $y_{n+1}$:

$$ y_{n+1} = \frac{y_n}{1 - z}. $$ {#eq:ode-implicit-factor}

Nếu phần thực của $z$ không lớn hơn 0 thì $|1 - z| \ge 1$, và hệ số có độ lớn không quá 1. Miền ổn định chứa cả nửa trái mặt phẳng. Mọi quá trình phân rã vẫn là phân rã, dù bước dài bao nhiêu. Năm 1963, Germund Dahlquist gọi một phương pháp có tính chất này là *ổn định A* [@dahlquist1963]. Theo lập luận ở trên, không có phương pháp Runge-Kutta hiện nào ổn định A.

Với một quá trình phân rã nhanh, $z$ lớn và âm, và hệ số $1/(1 - z)$ gần bằng 0. Bước ẩn không chỉ giữ cho mode nhanh bị chặn. Nó xoá mode ấy đi. Với $h = 600$ s, hệ số cho poloni là $1/(1 + 600 \times 4240{,}2) = 3{,}9 \times 10^{-7}$.

Với một hệ tuyến tính $\mathbf{y}' = A\mathbf{y}$, @eq:ode-implicit trở thành $(I - hA)\mathbf{y}_{n+1} = \mathbf{y}_n$. Mỗi bước giải một hệ phương trình tuyến tính. Với hai phương trình, quy tắc Cramer làm được việc đó:

```go file=examples/F5/rk4/rk4.go region=implicit
// Implicit takes one implicit Euler step of the length h for the linear
// system y' = A y of two equations. The step uses the slope at its end, so it
// solves (I - h A) y_new = y, here by Cramer's rule.
func Implicit(a [2][2]float64, y [2]float64, h float64) [2]float64 {
    m00, m01 := 1-h*a[0][0], -h*a[0][1]
    m10, m11 := -h*a[1][0], 1-h*a[1][1]
    det := m00*m11 - m01*m10
    return [2]float64{(m11*y[0] - m01*y[1]) / det, (m00*y[1] - m10*y[0]) / det}
}
```

Với $\mathbf{f}$ phi tuyến, mỗi bước giải @eq:ode-implicit bằng phương pháp Newton của Chương 3 (@sec:rts-newton), với ma trận các đạo hàm riêng của $\mathbf{f}$. Một hệ lớn cần các phương pháp của Chương 8 cho các phương trình tuyến tính của mỗi bước Newton. Khối lượng tính toán ấy ở mỗi bước là cái giá của một phương pháp ẩn. Nó đáng bỏ ra khi bước ổn định dài hơn nhiều so với giới hạn của các phương pháp hiện.

Hàm kiểm thử theo dõi sự phân rã trong một giờ với các bước từ 1 s tới 600 s, so với @eq:ode-bipo-exact:

```go file=examples/F5/rk4/rk4_test.go region=stiffimplicit
func ExampleImplicit() {
    l1, l2 := math.Ln2/(19.9*60), math.Ln2/163.47e-6
    a := [2][2]float64{{-l1, 0}, {l1, -l2}}
    n1 := math.Exp(-l1 * 3600)
    n2 := l1 / (l2 - l1) * (n1 - math.Exp(-l2*3600))
    fmt.Printf("exact after 1 h: Bi %.5f, Po %.4e\n", n1, n2)
    for _, h := range []float64{1, 10, 60, 600} {
        y := [2]float64{1, 0}
        for range int(3600 / h) {
            y = Implicit(a, y, h)
        }
        fmt.Printf("h = %3.0f s: Bi %.5f (%+.2f%%), Po %.4e (%+.2f%%)\n", h, y[0], 100*(y[0]/n1-1), y[1],
            100*(y[1]/n2-1))
    }
    // Output:
    // exact after 1 h: Bi 0.12370, Po 1.6936e-08
    // h =   1 s: Bi 0.12378 (+0.06%), Po 1.6946e-08 (+0.06%)
    // h =  10 s: Bi 0.12445 (+0.61%), Po 1.7038e-08 (+0.61%)
    // h =  60 s: Bi 0.12818 (+3.62%), Po 1.7549e-08 (+3.62%)
    // h = 600 s: Bi 0.16644 (+34.55%), Po 2.2787e-08 (+34.55%)
}
```

Không bước nào mất ổn định. Bước 600 s dài gấp 1,27 triệu lần giới hạn của phương pháp Euler. Giờ đây sai số đến từ bậc của phương pháp, không phải từ sự mất ổn định. Bước Euler ẩn có bậc 1, như phương pháp Euler. Từ 1 s tới 10 s, sai số tăng từ 0,06 lên 0,61 phần trăm, đúng bằng thừa số 10 của bước. Với 60 s, sai số là 3,6 phần trăm. Sáu bước 600 s lệch 35 phần trăm, và @fig:ode-stiff (b) cho thấy chúng tụt lại bao xa. Dù vậy, chúng vẫn phân rã. Phương pháp Euler với cùng bước ấy sẽ nhân khoảng cách tới $P$ với $1 - h\lambda_\mathrm{Po} = -2{,}5 \times 10^6$ sau mỗi bước.

Ở mọi hàng, poloni có cùng sai số phần trăm với bismut. Bước ẩn giữ tỉ số giữa hai lượng ở đúng @eq:ode-bipo-ratio với mọi bước, như @exr:ode-implicit-ratio chỉ ra. Khi còn cần cả độ chính xác, có những phương pháp ẩn bậc cao hơn. Curtiss và Hirschfelder đã xây dựng các công thức vi phân lùi, còn các phương pháp Runge-Kutta ẩn đạt bậc 5 chỉ với ba nấc. Hairer và Wanner trình bày cả hai [@hairer1996]. Các thư viện cho hệ cứng, như `Radau` và `BDF` của SciPy, dùng những phương pháp này.

## Sao chổi có cứng không?

Quỹ đạo không có quá trình phân rã nhanh nào. Chuyển động nhanh nhất của nó là cú ngoặt của sao chổi tại điểm cận nhật, với tốc độ góc $v/q = 0{,}0401/0{,}3392 = 0{,}118$ mỗi ngày. Với một quỹ đạo, $z$ nằm gần trục ảo, với $|z|$ cỡ $h$ nhân tốc độ ấy. Ở đó RK4 ổn định tới $|z| = 2\sqrt{2}$, nên các bước tới khoảng 24 ngày vẫn ổn định. Các bước thích nghi ở @sec:ode-adaptive dài 0,374 ngày tại điểm cận nhật với dung sai $10^{-10}$. Độ chính xác quyết định chúng, không phải tính ổn định. Sao chổi không cứng, và một phương pháp hiện như RK4 là công cụ đúng cho nó.

::: check chk:ode-stiff
1. Một quá trình phân rã có hằng số $\lambda = 50\ \mathrm{s^{-1}}$. Bước ổn định dài nhất của phương pháp Euler là bao nhiêu? Của RK4?
2. Đi một bước của $y' = -10y$ từ $y(0) = 1$ với $h = 1$, bằng phương pháp Euler và bằng bước Euler ẩn. So sánh cả hai với giá trị đúng.
3. Một hệ chỉ có một hằng số tốc độ $10^6\ \mathrm{s^{-1}}$, và bạn chỉ cần nghiệm của nó trong 5 μs đầu. Hệ đó có cứng không?
:::
