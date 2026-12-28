---
title: Đạo hàm của số liệu đo
source: content/F5-computational-physics/04-derivatives-and-interpolation/05-drv-noisy-data.md
source_hash: "2910e599"
translator: agent
reviewed_by: ""
---

Trong @sec:drv-best-step, sai số của mỗi giá trị là sai số làm tròn, cỡ $10^{-16}$ lần giá trị đó. Một giá trị đo có sai số lớn hơn nhiều. Một mốc thời gian chạy có độ bất định 0,02 s, và một cảm biến khoảng cách rẻ tiền có độ bất định cỡ một milimét. Sự cân bằng của @sec:drv-best-step vẫn đúng, nhưng nó dời tới những bước lớn hơn nhiều.

## Nhiễu trong một sai phân

Giả sử một cảm biến đọc các giá trị $y_j = f(t_j) + e_j$ tại các thời điểm $t_j = j\,\Delta t$, với $\Delta t$ là khoảng lấy mẫu. Giả sử các sai số $e_j$ độc lập, có trung bình 0 và độ lệch chuẩn $\sigma$. Một sai phân không nhất thiết phải dùng các số đọc kề nhau. Với bước $h = k\,\Delta t$, sai phân trung tâm là $(y_{j+k} - y_{j-k})/(2h)$. Sai số của nó có hai phần. Một phần là sai số cắt cụt của @eq:drv-central-error. Phần kia là $(e_{j+k} - e_{j-k})/(2h)$, tức là nhiễu. Hiệu của hai sai số độc lập có độ lệch chuẩn $\sqrt2\,\sigma$. Sai phân cấp hai có các trọng số 1, $-2$ và 1, nên nhiễu của nó có phương sai $(1 + 4 + 1)\sigma^2/h^4$. Do đó

$$ \sigma_{D_0} = \frac{\sigma}{\sqrt2\,h}, \qquad \sigma_{D^2} = \frac{\sqrt6\,\sigma}{h^2}. $$ {#eq:drv-noise}

Các biểu thức này có cùng dạng với các số hạng làm tròn của @sec:drv-best-step, với $\sigma$ thay cho sai số làm tròn. Giảm bước đi một nửa thì nhiễu của hệ số góc tăng gấp đôi, còn nhiễu của sai phân cấp hai tăng gấp bốn. Cuộc chạy của @sec:drv-differences đã cho thấy quy tắc thứ nhất. Tốc độ tính bằng sai phân trung tâm với $h = 10$ m có độ bất định chỉ bằng một nửa so với tốc độ trên 10 m.

Cộng độ lớn của sai số cắt cụt với độ lệch chuẩn của nhiễu, như @sec:drv-best-step đã cộng hai cận. Tổng $h^2 \lvert f''' \rvert/6 + \sigma/(\sqrt2\,h)$ nhỏ nhất tại

$$ h_\sigma = \left(\frac{3\sigma}{\sqrt2\,\lvert f''' \rvert}\right)^{1/3}. $$ {#eq:drv-noisy-step}

Đây là @eq:drv-central-best với $\sigma/\sqrt2$ thay cho $\epsilon_\mathrm{m}\lvert f \rvert/2$. Bước chỉ tăng theo căn bậc ba của nhiễu. Nhiễu lớn hơn một nghìn lần đòi hỏi bước lớn hơn mười lần.

## Một lò xo mô phỏng

Xét một vật nặng gắn vào lò xo, có vị trí $f(t) = A \sin \omega t$, với $A = 0{,}1$ m và $\omega = 2\pi$ rad/s. Một cảm biến đọc vị trí đó sau mỗi 0,01 s, với các sai số độc lập $\sigma = 1$ mm. Các số đọc là mô phỏng: đoạn kiểm thử cộng nhiễu chuẩn từ một hạt giống cố định, nên lần nào nó cũng in ra cùng các con số. Biên độ của vận tốc là $A\omega = 0{,}628$ m/s. Bước nhỏ nhất, $h = 0{,}01$ s, cho nhiễu $\sigma/(\sqrt2\,h) = 0{,}071$ m/s, bằng 11 phần trăm biên độ đó. Đạo hàm cấp ba không vượt quá $A\omega^3 = 24{,}8$ m/s³. Vậy @eq:drv-noisy-step cho $h_\sigma = 0{,}044$ s, khoảng bốn khoảng lấy mẫu.

Đoạn kiểm thử tính vận tốc tại 300 thời điểm, tức ba chu kì của chuyển động, và in ra căn quân phương của sai số ở mỗi bước. Các dòng kết quả bắt đầu bằng `line` thuộc về phần tiếp theo.

```go file=examples/F5/diff/noisy_test.go region=noisyexample
func ExampleLineSlope() {
    y, dt := spring(), 0.01
    rms := func(d func(j int) float64) float64 {
        s := 0.0
        for j := 50; j < 350; j++ { // three periods
            e := d(j) - 0.2*math.Pi*math.Cos(2*math.Pi*float64(j)*dt)
            s += e * e
        }
        return math.Sqrt(s / 300)
    }
    for _, k := range []int{1, 2, 4, 8, 16} {
        e := rms(func(j int) float64 { return (y[j+k] - y[j-k]) / (2 * float64(k) * dt) })
        fmt.Printf("central, h = %.2f s: rms error %.4f m/s\n", float64(k)*dt, e)
    }
    for _, m := range []int{2, 4, 6, 8} {
        e := rms(func(j int) float64 { return LineSlope(y, j, m, dt) })
        fmt.Printf("line, %2d points: rms error %.4f m/s\n", 2*m+1, e)
    }
    // Output:
    // central, h = 0.01 s: rms error 0.0653 m/s
    // central, h = 0.02 s: rms error 0.0377 m/s
    // central, h = 0.04 s: rms error 0.0194 m/s
    // central, h = 0.08 s: rms error 0.0201 m/s
    // central, h = 0.16 s: rms error 0.0707 m/s
    // line,  5 points: rms error 0.0338 m/s
    // line,  9 points: rms error 0.0142 m/s
    // line, 13 points: rms error 0.0102 m/s
    // line, 17 points: rms error 0.0127 m/s
}
```

Sai số giảm từ 0,065 m/s ở $h = 0{,}01$ s xuống 0,019 m/s ở $h = 0{,}04$ s, rồi lại tăng ở các bước dài hơn. Các chấm rỗng trên @fig:drv-noise (b) biểu diễn các sai số này. Nhiễu và sai số cắt cụt độc lập với nhau, nên các bình phương trung bình của chúng cộng lại. Sai số cắt cụt có bình phương trung bình $(A\omega^3 h^2/6)^2/2$, vì $\cos^2$ có trung bình $1/2$ trên một chu kì. Cùng với nhiễu từ @eq:drv-noise, điều này dự đoán 0,071; 0,035; 0,018; 0,021 và 0,075 m/s cho năm bước. Các giá trị đo được khớp với dự đoán trong phạm vi 10 phần trăm. Ở $h = 0{,}16$ s, ước lượng Taylor hơi cao, vì $\omega h = 1$ không nhỏ.

## Một đường thẳng qua cửa sổ

Sai phân trung tâm với $h = 0{,}04$ s chỉ dùng hai trong chín số đọc từ $y_{j-4}$ đến $y_{j+4}$. Nó bỏ đi bảy số đọc ở giữa. Một đường thẳng khớp với cả chín số đọc bằng phương pháp bình phương tối thiểu thì dùng tất cả. Đánh số $2m + 1$ số đọc của cửa sổ bằng $k = -m, \dots, m$. Các thời điểm $kh$ của chúng đối xứng qua 0, ở đây với $h = \Delta t$. Vì vậy hệ số góc của đường thẳng có dạng gọn:

$$ \hat b = \frac{\sum_{k=-m}^{m} k\,y_{j+k}}{h \sum_{k=-m}^{m} k^2}, \qquad \sum_{k=-m}^{m} k^2 = \frac{m(m + 1)(2m + 1)}{3}. $$ {#eq:drv-line-slope}

Với $m = 1$, đây chính là sai phân trung tâm. Hàm `LineSlope` tính hệ số góc này.

```go file=examples/F5/diff/noisy.go region=lineslope
// LineSlope returns the slope of the least-squares straight line through the
// 2m+1 values y[j-m], ..., y[j+m], taken at the spacing h. The line's slope is
// the sum of k y[j+k] over k = -m, ..., m, divided by h times the sum of k².
// For m = 1 it is the central difference with the step h.
func LineSlope(y []float64, j, m int, h float64) float64 {
    s, q := 0.0, 0.0
    for k := -m; k <= m; k++ {
        s += float64(k) * y[j+k]
        q += float64(k * k)
    }
    return s / (q * h)
}
```

Nhiễu của $\hat b$ suy ra từ các trọng số $k/(h \sum k^2)$ của nó. Phương sai của nó là $\sigma^2/(h^2 \sum k^2) = 3\sigma^2/\big(h^2 m(m + 1)(2m + 1)\big)$. Độ lệch chuẩn của nó giảm như $m^{-3/2}$ khi $m$ lớn. Sai phân trung tâm trên cùng cửa sổ đó, với bước $mh$, chỉ giảm như $1/m$.

Sai số cắt cụt suy ra từ định lí Taylor, nếu $f$ có các đạo hàm liên tục tới cấp năm. Viết $y_{j+k} = f + f' kh + f'' k^2h^2/2 + f''' k^3h^3/6 + \dots$, với các đạo hàm lấy tại $t_j$. Nhân với $k$ rồi lấy tổng trên cửa sổ. Các tổng lũy thừa lẻ của $k$ triệt tiêu, và

$$ \hat b = f'(t_j) + \frac{f'''(t_j)\,h^2}{6} \frac{\sum k^4}{\sum k^2} + O(h^4), \qquad \frac{\sum k^4}{\sum k^2} = \frac{3m^2 + 3m - 1}{5}. $$ {#eq:drv-line-bias}

Với chín số đọc, $m = 4$, thừa số $\sum k^4/(6\sum k^2)$ bằng 1,97. Sai phân trung tâm với bước $4h$ thì có thừa số $16/6 = 2{,}67$. Nhiễu của nó là $\sigma/(4\sqrt2\,h) = 0{,}177\,\sigma/h$, so với $\sigma/(\sqrt{60}\,h) = 0{,}129\,\sigma/h$ của đường thẳng. Vậy đường thẳng qua chín số đọc có nhiễu nhỏ hơn và sai số cắt cụt nhỏ hơn. Bốn dòng cuối của kết quả xác nhận điều đó: 0,0142 m/s với đường thẳng qua 9 điểm, so với 0,0194 m/s. Đường thẳng qua 13 điểm cho 0,0102 m/s, khoảng một nửa sai số của sai phân trung tâm tốt nhất.

Đường thẳng cục bộ này là *bộ lọc Savitzky-Golay* đơn giản nhất [@savitzky1964]. Một đa thức cục bộ bậc cao hơn còn giảm sai số cắt cụt hơn nữa. Spline nội suy của @sec:drv-interpolation là công cụ sai ở đây. Nó đi qua mọi điểm có nhiễu, và các trọng số hệ số góc của nó khuếch đại nhiễu nhiều hơn một sai phân trung tâm.

::: figure fig:drv-noise {fig=f5-04-noise width=1}
Vận tốc của một vật nặng gắn vào lò xo được mô phỏng, $0{,}1 \sin 2\pi t$ m, tính từ các vị trí đọc sau mỗi 0,01 s với nhiễu 1 mm. Các số đọc là mô phỏng, với nhiễu của đoạn kiểm thử trong examples/F5/diff. (a) Trong giây đầu tiên. Đường cong màu đen là vận tốc thật, còn các chấm rỗng là các sai phân trung tâm với $h = 0{,}01$ s. Các chấm màu nhấn là hệ số góc của các đường thẳng qua 13 số đọc. (b) Sai số quân phương trên ba chu kì theo nửa bề rộng $H$ của cửa sổ. $H$ bằng $h$ với sai phân trung tâm và bằng $mh$ với đường thẳng. Chấm rỗng: sai phân trung tâm. Chấm màu nhấn: đường thẳng qua cửa sổ. Các đường nét đứt là dự đoán từ @eq:drv-noise, @eq:drv-central-error và @eq:drv-line-bias.
:::

## Đạo hàm cấp hai

Tính gia tốc từ vị trí còn tệ hơn. Với $h = 0{,}01$ s, @eq:drv-noise cho nhiễu $\sqrt6\,\sigma/h^2 = 24{,}5$ m/s². Biên độ của gia tốc chỉ là $A\omega^2 = 3{,}95$ m/s². Sai số cắt cụt của @eq:drv-second là $h^2 \lvert f'''' \rvert/12$. Tổng $h^2\lvert f'''' \rvert/12 + \sqrt6\,\sigma/h^2$ nhỏ nhất khi hai số hạng bằng nhau, tức là tại

$$ h = \left(\frac{12\sqrt6\,\sigma}{\lvert f'''' \rvert}\right)^{1/4}. $$

Với $\lvert f'''' \rvert \le A\omega^4 = 156$ m/s⁴, bước này bằng 0,117 s, khoảng mười hai khoảng lấy mẫu. Khi đó mỗi số hạng bằng 0,18 m/s², và tổng của chúng bằng 9 phần trăm biên độ. Mỗi lần lấy đạo hàm của số liệu đo đều làm mất độ chính xác, và đạo hàm cấp hai mất nhiều hơn cấp một. Đó là một lí do khiến điện thoại có gia tốc kế, một dụng cụ đo trực tiếp gia tốc. Bài thực hành ở mục sau dùng nó.

::: check chk:drv-noisy
1. Các số đọc với $\sigma = 2$ mm được lấy sau mỗi 0,02 s. Nhiễu của sai phân trung tâm với bước $h = \Delta t$ là bao nhiêu? Với $h = 4\,\Delta t$ thì sao?
2. Với đường thẳng qua năm số đọc, $m = 2$, hãy tìm độ lệch chuẩn của hệ số góc theo đơn vị $\sigma/h$.
3. Nếu $\sigma$ tăng 8 lần thì bước tốt nhất của @eq:drv-noisy-step tăng bao nhiêu lần?
:::
