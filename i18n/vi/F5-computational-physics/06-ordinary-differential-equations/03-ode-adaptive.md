---
title: Bước thích nghi
source: content/F5-computational-physics/06-ordinary-differential-equations/03-ode-adaptive.md
source_hash: "50f67a3f"
translator: agent
reviewed_by: ""
---

Tại điểm cận nhật, sao chổi Encke chuyển động với tốc độ 69,50 km/s; tại điểm viễn nhật, tốc độ chỉ còn 5,75 km/s, chậm hơn 12 lần. Tỉ số này bằng $(1 + e)/(1 - e) = 12{,}08$. Gần Mặt Trời, quỹ đạo của nó ngoặt một góc lớn chỉ trong vài ngày. Ở xa, một tháng trôi qua mà nó gần như không đổi hướng. Một bước cố định phải đủ ngắn cho điểm cận nhật, và như thế là lãng phí trên phần còn lại của quỹ đạo. Theo định luật thứ hai của Kepler, sao chổi chỉ ở gần Mặt Trời trong một thời gian ngắn: trong 1207 ngày của một vòng, nó chỉ có 60 ngày nằm trong khoảng 30 ngày quanh điểm cận nhật. Một bước biết thích ứng với chuyển động có thể ngắn ở đó và dài ở những chỗ khác. Muốn chọn được bước như vậy, chương trình cần ước lượng sai số của từng bước.

## Phép chia đôi bước

Thực hiện một bước RK4 có độ dài $h$, được kết quả $\mathbf{y}_\mathrm{one}$. Từ cùng điểm xuất phát, thực hiện hai bước có độ dài $h/2$, được kết quả $\mathbf{y}_\mathrm{two}$. Gọi $\mathbf{y}$ là nghiệm đúng tại điểm cuối. Sai số của một bước RK4 có bậc $h^5$. Với bước ngắn, số hạng chính của nó là $\mathbf{C} h^5$, trong đó $\mathbf{C}$ gần như bằng nhau cho cả hai kết quả:

$$ \mathbf{y}_\mathrm{one} \approx \mathbf{y} + \mathbf{C} h^5, \qquad \mathbf{y}_\mathrm{two} \approx \mathbf{y} + 2\mathbf{C}\Bigl(\frac{h}{2}\Bigr)^5 = \mathbf{y} + \frac{1}{16}\mathbf{C} h^5. $$

Kết quả thứ hai mắc hai sai số, mỗi sai số nhỏ hơn 32 lần. Lấy phương trình thứ hai trừ phương trình thứ nhất. Nghiệm đúng bị khử, và còn lại $\mathbf{y}_\mathrm{two} - \mathbf{y}_\mathrm{one} \approx -\tfrac{15}{16}\mathbf{C} h^5$. Sai số của $\mathbf{y}_\mathrm{two}$ là $\tfrac{1}{16}\mathbf{C} h^5$, do đó

$$ \mathbf{y}_\mathrm{two} - \mathbf{y} \approx \frac{\mathbf{y}_\mathrm{one} - \mathbf{y}_\mathrm{two}}{15}. $$ {#eq:ode-doubling}

Đây chính là phép ước lượng từ hai bước ở Chương 5 (@eq:qdr-two-step), với $2^4 - 1 = 15$ cho một phương pháp bậc 4. Nó không cần đến nghiệm đúng. Đem ước lượng này trừ khỏi $\mathbf{y}_\mathrm{two}$ thì số hạng chứa $h^5$ mất đi, và kết quả đã hiệu chỉnh có sai số một bước bậc $h^6$. Hàm `Double` trả về trạng thái đã hiệu chỉnh cùng độ lớn của ước lượng, tính theo phần của độ lớn trạng thái:

```go file=examples/F5/rk4/rk4.go region=double
// Double takes one RK4 step of the length h and two of the length h/2 from
// (t, y). The error of one step goes as h^5, so the difference of the two
// results is about 15 times the error of the second. Double returns the
// second result with that error taken off, and the estimate of the error,
// as a length relative to the length of the state.
func Double(f Func, t float64, y []float64, h float64) ([]float64, float64) {
    one := Step(f, t, y, h)
    two := Step(f, t+h/2, Step(f, t, y, h/2), h/2)
    out := make([]float64, len(y))
    var e2, y2 float64
    for i := range y {
        d := (two[i] - one[i]) / 15
        out[i] = two[i] + d
        e2 += d * d
        y2 += two[i] * two[i]
    }
    return out, math.Sqrt(e2 / y2)
}
```

Một bước chia đôi tốn 12 lần tính độ dốc, so với 8 lần cho hai nửa bước thông thường. Độ dốc đầu tiên của bước dài và của nửa bước đầu là một, nên một chương trình viết cẩn thận chỉ cần 11 lần. Phép kiểm thử so sánh ước lượng với sai số thật của $\mathbf{y}_\mathrm{two}$ tại điểm cận nhật; giá trị đúng ở đây lấy từ 1000 bước ngắn hơn nhiều:

```go file=examples/F5/rk4/rk4_test.go region=double
func ExampleDouble() {
    mu, y0, _ := Encke()
    f := Kepler(mu)
    for _, h := range []float64{0.4, 0.2, 0.1} {
        fine := Fixed(Step, f, 0, y0, h/1000, 1000)
        two := Step(f, h/2, Step(f, 0, y0, h/2), h/2)
        _, est := Double(f, 0, y0, h)
        d := math.Sqrt((two[0]-fine[0])*(two[0]-fine[0]) + (two[1]-fine[1])*(two[1]-fine[1]) +
            (two[2]-fine[2])*(two[2]-fine[2]) + (two[3]-fine[3])*(two[3]-fine[3]))
        n := math.Sqrt(two[0]*two[0] + two[1]*two[1] + two[2]*two[2] + two[3]*two[3])
        fmt.Printf("h = %.1f days: estimate %.3e, true error %.3e\n", h, est, d/n)
    }
    // Output:
    // h = 0.4 days: estimate 8.231e-11, true error 8.222e-11
    // h = 0.2 days: estimate 2.574e-12, true error 2.573e-12
    // h = 0.1 days: estimate 8.044e-14, true error 8.053e-14
}
```

Ước lượng khớp với sai số thật tới 0,1 phần trăm. Khi bước giảm một nửa, sai số giảm $8{,}231/0{,}2574 = 32{,}0$ lần, tức là $2^5$, đúng như phải có với sai số một bước bậc $h^5$.

## Chọn bước tiếp theo

Chương trình đòi một *dung sai* `Tol`: sai số lớn nhất của một bước mà nó chấp nhận, tính theo phần của độ lớn trạng thái. Một bước có độ dài $h$ cho ước lượng `err`. Sai số tỉ lệ với $h^5$, nên bước cho đúng bằng dung sai là $h\,(\mathrm{Tol}/\mathrm{err})^{1/5}$. Để an toàn, chương trình chỉ lấy 0,9 của giá trị đó:

$$ h_\mathrm{new} = 0.9\,h\,\Bigl(\frac{\mathrm{Tol}}{\mathrm{err}}\Bigr)^{1/5}. $$ {#eq:ode-new-step}

Nó còn giữ $h_\mathrm{new}$ trong khoảng từ $h/4$ đến $4h$, để một ước lượng bất thường không đẩy bước đi quá xa. Nếu $\mathrm{err} \le \mathrm{Tol}$, bước được nhận, và bước sau bắt đầu với $h_\mathrm{new}$. Nếu $\mathrm{err} > \mathrm{Tol}$, bước bị loại và được làm lại với $h_\mathrm{new}$, lúc này ngắn hơn. Các độ dốc của bước bị loại là phí công, nhưng vẫn phải tính vào chi phí. Bước cuối cùng, nếu vượt quá thời điểm kết thúc, được cắt ngắn để dừng đúng tại đó.

```go file=examples/F5/rk4/rk4.go region=solver
// Solver integrates y' = f(t, y) with an adaptive step. Each step is a
// doubled RK4 step. The step is kept when its error estimate is at most Tol;
// either way the next step is h times 0.9 (Tol/err)^(1/5), kept between h/4
// and 4h.
type Solver struct {
    F     Func
    T     float64
    Y     []float64
    H     float64 // the length of the next step
    Tol   float64 // the largest error of one step, relative to the length of the state
    Steps int     // the steps kept
    Lost  int     // the steps tried and thrown away
}

// Advance takes one step that is kept, cut short if it would pass t1, and
// returns its length.
func (s *Solver) Advance(t1 float64) float64 {
    for {
        h, last := s.H, false
        if s.T+h >= t1 {
            h, last = t1-s.T, true
        }
        y, err := Double(s.F, s.T, s.Y, h)
        grow := 4.0
        if err > 0 {
            grow = min(4, max(0.25, 0.9*math.Pow(s.Tol/err, 0.2)))
        }
        if err > s.Tol {
            s.Lost++
            s.H = h * grow
            continue
        }
        s.Steps++
        s.Y = y
        if last {
            s.T = t1
        } else {
            s.T += h
        }
        if !last || grow < 1 {
            s.H = h * grow
        }
        return h
    }
}

// To advances the solver to the time t1 and returns the state there.
func (s *Solver) To(t1 float64) []float64 {
    for s.T < t1 {
        s.Advance(t1)
    }
    return s.Y
}
```

Trạng thái của sao chổi Encke tính bằng au và au trên ngày. Độ lớn của nó chủ yếu do khoảng cách tới Mặt Trời quyết định, nên dung sai gần với sai số của một bước tính theo phần của khoảng cách ấy.

## Các bước dọc theo quỹ đạo

Phép kiểm thử theo sao chổi Encke đi hết một vòng quỹ đạo kể từ điểm cận nhật, với năm dung sai. Nó đếm số bước được nhận và bị loại, cho biết bước ngắn nhất, bước dài nhất và sai số ở cuối:

```go file=examples/F5/rk4/rk4_test.go region=solver
func ExampleSolver() {
    mu, y0, p := Encke()
    fmt.Println("tol      steps  lost  slopes  shortest  longest  error (au)")
    for _, tol := range []float64{1e-8, 1e-9, 1e-10, 1e-11, 1e-12} {
        s := Solver{F: Kepler(mu), Y: y0, H: 1, Tol: tol}
        lo, hi := math.Inf(1), 0.0
        for s.T < p {
            h := s.Advance(p)
            if s.T < p {
                lo, hi = min(lo, h), max(hi, h)
            }
        }
        fmt.Printf("%7.0e  %5d  %4d  %6d  %8.3f  %7.2f  %10.2e\n", tol, s.Steps, s.Lost, 12*(s.Steps+s.Lost), lo, hi,
            math.Hypot(s.Y[0]-y0[0], s.Y[1]-y0[1]))
    }
    // Output:
    // tol      steps  lost  slopes  shortest  longest  error (au)
    //   1e-08    101    13    1368     0.941    55.15    1.44e-05
    //   1e-09    158     5    1956     0.593    40.04    1.60e-06
    //   1e-10    250     2    3024     0.374    28.41    1.71e-07
    //   1e-11    396     2    4776     0.236    18.68    1.80e-08
    //   1e-12    627     3    7560     0.149    12.25    1.84e-09
}
```

@fig:ode-steps cho thấy các bước ứng với dung sai $10^{-10}$. Bước ngắn nhất, 0,374 ngày, rơi vào điểm cận nhật, còn bước dài nhất, 28,4 ngày, rơi vào điểm viễn nhật. Bước dài nhất gấp 76 lần bước ngắn nhất. Trong 250 bước, có 90 bước nằm trong khoảng 30 ngày quanh điểm cận nhật, quãng thời gian chỉ chiếm 5 phần trăm chu kì.

::: figure fig:ode-steps {fig=f5-06-steps width=1 interactive=ode-step}
Bước thích nghi của RK4 trên quỹ đạo của sao chổi Encke quanh riêng Mặt Trời, với dung sai $10^{-10}$, trong một chu kì kể từ điểm cận nhật. (a) Quỹ đạo, với một chấm ở cuối mỗi bước trong 250 bước. Các chấm dồn dày gần Mặt Trời. (b) Độ dài của từng bước theo thời gian kể từ điểm cận nhật, trên thang logarit. Các bước dài từ 0,37 ngày ở điểm cận nhật tới 28 ngày ở điểm viễn nhật. Đường nét đứt là bước cố định 0,085 ngày, bước đạt sai số $10^{-8}$ của $a$ trong @ex:ode-step-tolerance.
:::

Mức tiết kiệm rất lớn. Với dung sai $10^{-11}$, sai số ở cuối là $1{,}80 \times 10^{-8}$ au, tức $8{,}1 \times 10^{-9}$ của $a$. Muốn vậy cần 396 bước và 4776 lần tính độ dốc. Bước cố định trong @ex:ode-step-tolerance cần tới 56 800 lần tính độ dốc, nhiều gấp 12 lần, mà sai số còn lớn hơn một chút.

Mỗi lần giảm dung sai mười lần, số bước tăng khoảng 1,58 lần: từ 101 lên 158, 250, 396 rồi 627. Đó là $10^{1/5}$, căn bậc năm trong @eq:ode-new-step. Một chương trình cần thêm chữ số đúng chỉ phải trả thêm rất ít.

## Sai số của một bước và sai số của cả lượt chạy

Dung sai không phải là sai số ở cuối. Với $\mathrm{Tol} = 10^{-10}$, sai số sau một vòng quỹ đạo là $1{,}71 \times 10^{-7}$ au. Con số đó bằng $7{,}7 \times 10^{-8}$ của $a$, gần gấp 800 lần dung sai. Có hai nguyên nhân cộng lại. Thứ nhất, mỗi bước trong 250 bước đều mắc một sai số, và các sai số này cộng dồn. Thứ hai, sai số về tốc độ làm thay đổi năng lượng của quỹ đạo, kéo theo thay đổi chu kì. Sao chổi tính được vì thế chạy trước hoặc tụt lại sau, mỗi ngày thêm một chút. Sai số dọc theo quỹ đạo của nó tiếp tục lớn dần theo thời gian, kể cả khi bước gây ra nó đã qua từ lâu.

Bảng cho thấy sai số ở cuối tỉ lệ với dung sai: mỗi lần giảm dung sai mười lần, sai số giảm từ 9,0 đến 9,8 lần. Vì vậy có thể kiểm tra một lượt chạy bằng cách chạy lại với dung sai nhỏ hơn mười lần. Nếu hai kết quả chênh nhau $\delta$, thì kết quả đầu sai khoảng $\delta$, còn kết quả sau sai khoảng một phần mười của $\delta$. Phép kiểm tra này tốn thêm một lượt chạy, và đó là một cách đơn giản và đáng tin để biết sai số ở cuối.

## Một cặp công thức hai bậc

Phép chia đôi bước dễ viết, nhưng 12 lần tính độ dốc của nó chỉ mua được một bước. Phần lớn các thư viện dùng một *cặp lồng nhau* (embedded pair). Hai công thức Runge-Kutta, bậc 4 và bậc 5, dùng chung các độ dốc, và hiệu hai kết quả của chúng cho ước lượng sai số. Năm 1980, John Dormand và Peter Prince tìm ra một cặp với 7 độ dốc [@dormand1980]. Độ dốc cuối cùng của nó cũng là độ dốc đầu tiên của bước sau, nên mỗi bước chỉ tốn 6 độ dốc mới. Kết quả được giữ lại là kết quả bậc cao hơn, giống như `Double` giữ trạng thái đã hiệu chỉnh. Hairer, Nørsett và Wanner cho các hệ số và một chương trình mẫu [@hairer1993].

## Những lần đi sát hành tinh

Một sao chổi đi ngang gần một hành tinh cũng cần bước ngắn ở đoạn đó. Lực hút của hành tinh thay đổi trong khoảng thời gian cỡ $d/u$. Ở đây $d$ là khoảng cách gần nhất và $u$ là tốc độ tương đối so với hành tinh. Bước thích nghi tự nhận ra khoảng thời gian ấy qua ước lượng sai số, không cần báo trước. Một bước cố định thì phải biết trước khi nào sao chổi đi qua và đi gần đến đâu. Trong mười năm của bộ dữ liệu, sao chổi Encke không đi sát hành tinh nào. Theo bộ dữ liệu `horizons-encke`, lần nó đến gần một hành tinh nhất là 0,19 au, gần Sao Thuỷ, ngày 6 tháng 11 năm 2023. Vì thế điểm cận nhật quyết định các bước ngắn nhất.

::: check chk:ode-adaptive
1. Một bước RK4 cho 1,000250, còn hai nửa bước cho 1,000310. Hãy ước lượng sai số của kết quả thứ hai và hiệu chỉnh nó.
2. Một bước dài 2 ngày có ước lượng $3{,}2 \times 10^{-9}$, với $\mathrm{Tol} = 10^{-10}$. Bước đó có được nhận không? Bước tiếp theo dài bao nhiêu?
3. Dung sai giảm một nửa. Số bước tăng lên bao nhiêu lần?
:::
