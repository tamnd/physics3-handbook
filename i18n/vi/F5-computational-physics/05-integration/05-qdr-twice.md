---
title: Lấy tích phân hai lần
source: content/F5-computational-physics/05-integration/05-qdr-twice.md
source_hash: "e1994598"
translator: agent
reviewed_by: ""
---

Một hệ dẫn đường quán tính không bao giờ thấy hàm dưới dấu tích phân dưới dạng một công thức. Nó nhận lần lượt từng số đọc của gia tốc, với bước cố định, và phải liên tục cập nhật vận tốc và vị trí. Ở đây quy tắc nào được dùng hầu như không quan trọng. Điều quan trọng là sai số của các số đọc truyền qua hai lần lấy tích phân như thế nào, và chúng tăng theo thời gian ra sao.

## Tích phân tích lũy

Giả sử các số đọc $a_0, a_1, a_2, \dots$ đến sau mỗi khoảng $\Delta t$, và vận tốc $v_0$ lúc đầu đã biết. Quy tắc hình thang trên một bước cho vận tốc sau mỗi bước từ vận tốc ở bước trước:

$$ v_i = v_{i-1} + \frac{\Delta t}{2}\,(a_{i-1} + a_i). $$ {#eq:qdr-running}

Cũng quy tắc đó, áp dụng cho các vận tốc, cho các vị trí từ một $x_0$ đã biết. Một thiết bị đứng yên lúc đầu có $v_0 = 0$, và ta chọn vị trí lúc đầu làm gốc, $x_0 = 0$. Trong Go:

```go file=examples/F5/quad/quad.go region=running
// Running returns the running integral of samples y taken every dt by the
// trapezoid rule: out[0] = 0 and out[i] = out[i-1] + dt (y[i-1] + y[i])/2.
func Running(y []float64, dt float64) []float64 {
    out := make([]float64, len(y))
    for i := 1; i < len(y); i++ {
        out[i] = out[i-1] + dt*(y[i-1]+y[i])/2
    }
    return out
}
```

Theo @sec:qdr-trapezoid, sai số của quy tắc trên một bước là $\Delta t^3 a''/12$. Với số đọc sau mỗi 0,01 s và một gia tốc thay đổi trong khoảng một phần mười giây, sai số này nhỏ. Sai số của các số đọc lớn hơn nhiều.

## Độ lệch nền

Viết mỗi số đọc dưới dạng gia tốc thật cộng với hai sai số:

$$ a_i = a(t_i) + b + e_i, $$

trong đó $b$ là *độ lệch nền*, như nhau ở mọi số đọc, còn $e_i$ là sai số ngẫu nhiên. Xét độ lệch nền trước. Quy tắc hình thang đúng chính xác với một hằng số và với một đường thẳng. Vì vậy độ lệch nền cộng thêm đúng $b t$ vào vận tốc, và đúng $b t^2/2$ vào vị trí:

$$ \delta v = b t, \qquad \delta x = \frac{b t^2}{2}. $$ {#eq:qdr-offset-drift}

Sai số vị trí tăng theo bình phương của thời gian. Đây chính là độ trôi ở phần mở đầu chương.

Có thể đo độ lệch nền khi thiết bị đứng yên, lúc gia tốc thật bằng 0. Giả sử $N_\mathrm{r}$ số đọc lúc đứng yên có giá trị trung bình $\hat b$ và độ lệch chuẩn $\sigma$. Trừ $\hat b$ khỏi mọi số đọc. Phần còn lại là sai số của $\hat b$, với độ bất định chuẩn $u(\hat b) = \sigma/\sqrt{N_\mathrm{r}}$. Theo @eq:qdr-offset-drift, phần này vẫn gây ra một độ trôi có độ bất định chuẩn $u(\hat b)\,t^2/2$. Điều này đúng nếu độ lệch nền không đổi trong suốt chuyển động. Một thay đổi nhiệt độ hay một độ nghiêng của thiết bị sẽ phá vỡ điều kiện đó.

## Nhiễu

Bây giờ xét các sai số ngẫu nhiên. Giả sử các $e_i$ độc lập, có giá trị trung bình 0 và độ lệch chuẩn $\sigma$. Sau $N$ bước, sai số vận tốc bằng $\Delta t$ nhân với tổng các sai số, với trọng số một nửa ở hai đầu. Bỏ qua các trọng số một nửa, vì chúng ít ảnh hưởng khi $N$ lớn. Tổng của $N$ sai số độc lập có phương sai $N\sigma^2$. Vậy sai số vận tốc có phương sai $N\Delta t^2 \sigma^2$, và với $t = N\Delta t$,

$$ \sigma_v = \sigma\sqrt{\Delta t\, t}. $$ {#eq:qdr-noise-v}

Vận tốc thực hiện một *bước ngẫu nhiên*: sai số của nó tăng theo căn bậc hai của thời gian.

Vị trí bằng $\Delta t$ nhân với tổng các vận tốc. Sai số $e_i$ đi vào mọi vận tốc sau bước $i$, nên nó đi vào vị trí $N - i$ lần. Do đó sai số vị trí là $\Delta t^2 \sum_i (N - i)\, e_i$, với phương sai $\Delta t^4 \sigma^2 \sum_i (N - i)^2$. Tổng các bình phương từ 1 tới $N$ gần bằng $N^3/3$. Với $t = N\Delta t$,

$$ \sigma_x = \sigma\sqrt{\frac{\Delta t\, t^3}{3}}. $$ {#eq:qdr-noise-x}

Woodman suy ra @eq:qdr-offset-drift và @eq:qdr-noise-x theo cùng cách cho các gia tốc kế của một hệ dẫn đường [@woodman2007]. Các công thức này cần các sai số độc lập. Một cảm biến lọc các số đọc của nó làm cho sai số của các số đọc kề nhau tương quan với nhau, và khi đó các thừa số thay đổi.

## Một giờ đứng yên

Phép thử mô phỏng một gia tốc kế đứng yên trong một giờ, với độ lệch nền và nhiễu của chiếc điện thoại. Đây là một mô phỏng, với hạt giống cố định. Nó in vận tốc và vị trí bên cạnh các giá trị của @eq:qdr-offset-drift:

```go file=examples/F5/quad/quad_test.go region=driftexample
func Example_drift() {
    // A simulated accelerometer at rest for an hour, read every 0.01 s, with
    // the offset 0.0163 m/s² and a random error of standard deviation 0.0314 m/s².
    const dt, b, sigma = 0.01, 0.0163, 0.0314
    g := splitmix{2026}
    a := make([]float64, 360001)
    for i := range a {
        a[i] = b + sigma*g.gauss()
    }
    v := Running(a, dt)
    x := Running(v, dt)
    fmt.Println("  t (s)   v (m/s)   b t    x (m)    b t²/2")
    for _, i := range []int{6000, 60000, 360000} {
        t := float64(i) * dt
        fmt.Printf("%6.0f  %7.3f  %6.3f  %8.0f  %8.0f\n", t, v[i], b*t, x[i], b*t*t/2)
    }
    // Output:
    // t (s)   v (m/s)   b t    x (m)    b t²/2
    //     60    0.983   0.978        28        29
    //    600    9.771   9.780      2920      2934
    //   3600   58.857  58.680    105830    105624
}
```

Ở mọi hàng, vận tốc và vị trí tính được đều nằm gần $b t$ và $b t^2/2$. Các chênh lệch đến từ nhiễu. Sau một giờ, @eq:qdr-noise-v cho $\sigma_v = 0{,}0314 \times \sqrt{0{,}01 \times 3600}$ m/s $= 0{,}19$ m/s. Vận tốc chênh với $b t$ 0,18 m/s, cỡ một độ lệch chuẩn. @eq:qdr-noise-x cho $\sigma_x = 392$ m, còn vị trí chênh với $b t^2/2$ 206 m.

Vậy chính độ lệch nền gây hại. Nếu đo trong 3,25 s lúc đứng yên, nó mang độ bất định $u(\hat b) = 0{,}0314/\sqrt{325} = 0{,}0017$ m/s², và vẫn trôi 11 km trong một giờ. Hãy so sánh hai độ trôi còn lại sau khi đã trừ độ lệch nền. Chia $u(\hat b)\,t^2/2$ cho $\sigma_x$, với $u(\hat b) = \sigma/\sqrt{N_\mathrm{r}}$, và viết $T_\mathrm{r} = N_\mathrm{r}\Delta t$ cho thời gian đứng yên. Tỉ số là

$$ \frac{u(\hat b)\,t^2/2}{\sigma_x} = \frac{\sqrt3}{2}\sqrt{\frac{t}{T_\mathrm{r}}}. $$ {#eq:qdr-drift-ratio}

Hai độ trôi bằng nhau khi chuyển động kéo dài bằng $\tfrac43$ khoảng thời gian đứng yên dùng để đo độ lệch nền. Khi chuyển động dài hơn thế, độ lệch nền còn dư thắng thế. Muốn giữ độ trôi nhỏ, hãy đo độ lệch nền lúc đứng yên lâu hơn thời gian chuyển động. Một hệ dẫn đường gắn trên người đi bộ làm điều này ở mỗi bước chân. Mỗi lần bàn chân đặt phẳng trên mặt đất, nó biết vận tốc bằng 0, và nó đặt lại tích phân [@woodman2007].

## Lấy tích phân làm trơn

Đạo hàm của dữ liệu có nhiễu còn nhiễu hơn chính dữ liệu (@sec:drv-noisy-data). Tích phân thì ngược lại. Mỗi bước cộng thêm một số đọc nhân với $\Delta t$, và các sai số ngẫu nhiên triệt tiêu nhau một phần trong tổng. Trong 0,75 s chuyển động của chiếc điện thoại, nhiễu 0,0314 m/s² ở mỗi số đọc chỉ để lại $\sigma_v = 0{,}0027$ m/s và $\sigma_x = 0{,}0012$ m. Chiếc điện thoại đạt 1,18 m/s và đi được 0,36 m. Vậy nhiễu bằng 0,2 phần trăm của tốc độ và 0,3 phần trăm của quãng đường. Trong khi đó, nhiễu ở mỗi số đọc bằng 0,2 phần trăm của gia tốc lớn nhất khi đẩy và 1,3 phần trăm của gia tốc do ma sát. Thứ làm hỏng một tích phân là sai số không tự triệt tiêu khi lấy trung bình: độ lệch nền.

::: check chk:qdr-twice
1. Một gia tốc kế có độ lệch nền 0,01 m/s². Sau bao lâu thì vị trí trôi đi 1 m? 1 km?
2. Các số đọc sau mỗi 0,002 s mang nhiễu 0,05 m/s². Tìm $\sigma_v$ và $\sigma_x$ sau 10 s.
3. Độ lệch nền được đo trong 2 s lúc đứng yên, và chuyển động kéo dài 8 s. Độ trôi nào lớn hơn, độ trôi do độ lệch nền còn dư hay độ trôi do nhiễu, và lớn hơn bao nhiêu lần?
:::
