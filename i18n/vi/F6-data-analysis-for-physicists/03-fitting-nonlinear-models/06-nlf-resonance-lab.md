---
title: "Thí nghiệm: tiếng ngân của một chiếc ly"
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/06-nlf-resonance-lab.md
source_hash: "ce2d9b95"
translator: agent:m1ch08
reviewed_by: ""
---

Gõ nhẹ vào một chiếc ly uống rượu, nó ngân lên ở một cao độ trong trẻo. Điện thoại có thể hiện phổ của âm thanh ấy, một đỉnh ở tần số của tiếng ngân. Độ rộng của đỉnh cho biết tiếng ngân tắt nhanh đến đâu, và phép khớp của chương này đo độ rộng đó. Cộng hưởng của chiếc ly nhà bạn sắc đến mức nào, và khi nào một phổ không trả lời được?

::: lab lab:nlf-glass (Hệ số phẩm chất của một chiếc ly từ phổ của nó) {kind=home kit=phone}
*Mục tiêu.* Ghi phổ của một chiếc ly được gõ bằng điện thoại. Khớp đỉnh bằng LM và tìm tâm $f_0$, độ rộng $\Gamma$, hệ số phẩm chất $Q = f_0/\Gamma$ và thời gian tắt của tiếng ngân, mỗi đại lượng kèm độ bất định. Tìm xem phương pháp ngừng hoạt động ở đâu.

*Dụng cụ.* Một điện thoại có ứng dụng miễn phí phyphox và công cụ Audio Spectrum của nó [@staacks2018]. Một chiếc ly uống rượu có miệng mỏng. Một cái thìa gỗ. Một căn phòng yên tĩnh. Một máy tính có Go, hoặc một bảng tính khớp được đường cong.

*Các bước.*

1. Mở công cụ Audio Spectrum. Trong phần cài đặt, chọn số mẫu lớn, chẳng hạn 16 384, nếu ứng dụng của bạn có. Ở 48 000 mẫu mỗi giây, một khối 16 384 mẫu kéo dài 0,341 s, và các ô của phổ cách nhau 2,93 Hz.
2. Một tay cầm ly ở phần bầu, đặt điện thoại cách khoảng 20 cm với micro hướng về phía ly.
3. Bật công cụ. Gõ nhẹ một lần vào miệng ly bằng thìa gỗ. Dừng công cụ khi đỉnh còn trên màn hình, và xuất phổ thành một bảng tần số và biên độ.
4. Tìm ô cao nhất. Giữ lại các ô cách nó không quá 60 Hz.
5. Khớp @eq:nlf-line ở dưới bằng LM. Xuất phát từ chiều cao và tần số của ô cao nhất, với $\Gamma = 10$ Hz. Các biên độ không kèm độ bất định nào, nên hãy nhân hệ số cho ma trận hiệp phương sai như ở @sec:nlf-covariance.
6. Tìm $Q$ và thời gian tắt $\tau = 1/(\pi\Gamma)$, kèm độ bất định lấy từ ma trận hiệp phương sai. Vẽ phần dư và đếm các chuỗi dấu của chúng.
7. Gõ và khớp thêm hai lần nữa, rồi so sánh ba kết quả.
8. Cầm ly ở phần chân, để bàn tay không còn hãm miệng ly. Gõ, ghi và khớp lại.

::: safety
Gõ nhẹ bằng gỗ, đừng bao giờ dùng kim loại. Ly mỏng có thể nứt. Nếu ly nứt, hãy dừng lại và nhặt các mảnh bằng một miếng vải, đừng dùng tay trần.
:::
:::

## Mô hình của đỉnh

Một tiếng ngân tắt theo $e^{-t/\tau}$ có phổ công suất là đường cộng hưởng của @eq:nlf-lorentz, với độ rộng toàn phần $\Gamma = 1/(\pi\tau)$. Điện thoại hiện phổ biên độ, tức căn bậc hai của công suất. Vậy gần đỉnh, biên độ theo
$$ a(f) = \frac{a_0}{\sqrt{1 + \left[ 2(f - f_0)/\Gamma \right]^2}} , $$ {#eq:nlf-line}
tức @eq:nlf-lorentz với $H = a_0^2$. Ở $f_0 \pm \Gamma/2$, biên độ đã giảm còn $a_0/\sqrt 2$. Hệ số phẩm chất là
$$ Q = \frac{f_0}{\Gamma} = \pi f_0 \tau , $$ {#eq:nlf-q}
số radian mà tiếng ngân đi được trong khi năng lượng của nó giảm $e$ lần. Mô hình không tuyến tính theo $f_0$ hay $\Gamma$, nên phép khớp là việc của LM.

*Số đọc mô phỏng.* Các phổ trong mục này là mô phỏng, không phải đo thật; chúng là bộ dữ liệu `phone-resonance`. Chúng được làm cho một chiếc ly cầm ở phần bầu, với $f_0 = 784.0$ Hz và $\Gamma = 12.0$ Hz. Khi đó thời gian tắt là $\tau = 26.5$ ms, và $Q = 65.3$. Cũng chiếc ly đó, cầm ở phần chân, có $f_0 = 790.0$ Hz và $\Gamma = 0.80$ Hz. Mô phỏng làm theo điện thoại: 48 000 mẫu mỗi giây, một khối 16 384 mẫu và tiếng ồn của căn phòng. Biên độ của mỗi ô tính theo đơn vị của ứng dụng. Phổ của chính bạn nên thay chỗ cho chúng.

## Một cách viết phép khớp

Mô hình là một hàm của gói `nlfit`:

```go file=examples/F6/nlfit/nlfit.go region=line
// Line is the amplitude spectrum of a ring near its peak,
// a0 / sqrt(1 + (2(f - f0)/Gamma)^2) with p = (a0, f0, Gamma): the square
// root of the resonance curve Lorentz with the height H = a0^2.
func Line(f float64, p []float64) float64 {
    z := 2 * (f - p[1]) / p[2]
    return p[0] / math.Sqrt(1+z*z)
}
```

Phép kiểm `TestGlass` làm các bước 4 đến 6 trên phổ mô phỏng của chiếc ly được cầm ở bầu. Bốn mươi mốt ô của nó chạy từ 726,6 đến 843,8 Hz, và ô cao nhất là 22,66 ở 785,16 Hz:

```go file=examples/F6/nlfit/nlfit_test.go region=glass
// The lab: the simulated spectrum of the held glass, 41 bins within 60 Hz
// of its highest one, fitted by Line. The readings have no stated
// uncertainty, so the covariance is scaled.
func TestGlass(t *testing.T) {
    d, err := ReadCSV(glass+"held.csv", 725, 845)
    if err != nil {
        t.Fatal(err)
    }
    res := LM(Line, d, []float64{22.66, 785.16, 10})
    V, err := Covariance(Line, d, res.P, true)
    if err != nil || !res.Converged || len(d.X) != 41 {
        t.Fatal("the fit failed")
    }
    f0, G := res.P[1], res.P[2]
    Q := f0 / G
    uQ := Q * math.Sqrt(V[1][1]/(f0*f0)+V[2][2]/(G*G)-2*V[1][2]/(f0*G))
    tau := 1 / (math.Pi * G)
    near(t, "a0", res.P[0], 23.14, 0.005)
    near(t, "f0", f0, 783.85, 0.005)
    near(t, "Gamma", G, 12.20, 0.005)
    near(t, "u(a0)", math.Sqrt(V[0][0]), 0.115, 0.0005)
    near(t, "u(f0)", math.Sqrt(V[1][1]), 0.049, 0.0005)
    near(t, "u(Gamma)", math.Sqrt(V[2][2]), 0.105, 0.0005)
    near(t, "s", math.Sqrt(res.Chi2/38), 0.167, 0.0005)
    near(t, "Q", Q, 64.25, 0.005)
    near(t, "u(Q)", uQ, 0.55, 0.005)
    near(t, "tau (ms)", 1000*tau, 26.09, 0.005)
    near(t, "u(tau) (ms)", 1000*tau*math.Sqrt(V[2][2])/G, 0.22, 0.005)
}
```

Độ bất định của $Q$ suy ra từ @eq:cov-law với hiệp phương sai của $f_0$ và $\Gamma$, như ở @sec:nlf-covariance.

## Bạn sẽ thấy gì

Trên phổ mô phỏng, LM hội tụ, và ma trận hiệp phương sai đã nhân hệ số cho:

| Đại lượng | Phép khớp | Giá trị của mô phỏng |
| --- | --- | --- |
| $a_0$ | $23.14 \pm 0.12$ | |
| $f_0$ | $783.85 \pm 0.05$ Hz | 784,0 Hz |
| $\Gamma$ | $12.20 \pm 0.11$ Hz | 12,0 Hz |
| $Q$ | $64.3 \pm 0.6$ | 65,3 |
| $\tau$ | $26.1 \pm 0.2$ ms | 26,5 ms |

Độ lệch chuẩn của phần dư là $s = 0.167$, theo đơn vị của ứng dụng, cho $41 - 3 = 38$ bậc tự do. Trong 41 phần dư có 24 phần dư dương, tạo thành 25 chuỗi. Với dấu ngẫu nhiên, @eq:gof-runs chờ đợi $1 + 2 \cdot 24 \cdot 17/41 = 20.9$ chuỗi. Vậy phần dư không có quy luật nào, như ô (b) của @fig:nlf-lab-spectrum cho thấy.

::: figure fig:nlf-lab-spectrum {fig=f6-03-lab-spectrum width=1}
Các phổ mô phỏng của thí nghiệm với chiếc ly, không phải số đo thật. (a) Phổ biên độ của chiếc ly cầm ở phần bầu, theo các ô cách nhau 2,93 Hz. Đường màu nhấn là phép khớp @eq:nlf-line với 41 ô từ 725 đến 845 Hz: $a_0 = 23.14$, $f_0 = 783.85$ Hz, $\Gamma = 12.20$ Hz. (b) Phần dư của phép khớp đó chia cho $s = 0.167$; 24 trong 41 phần dư dương, tạo thành 25 chuỗi. (c) Phổ của chiếc ly cầm ở phần chân. Đỉnh của nó chỉ rộng một hay hai ô, và phép khớp @eq:nlf-line không hội tụ.
:::

Phép khớp chính xác: $f_0$ tới 0,05 Hz, một phần sáu mươi độ rộng của một ô. Nhưng nó không đúng hẳn. Giá trị $\Gamma$ đã khớp nằm trên giá trị mô phỏng 12,0 Hz 1,9 độ bất định chuẩn, điều có thể xảy ra do tình cờ. Giá trị $f_0$ đã khớp nằm dưới 784,0 Hz 3 độ bất định chuẩn, điều hiếm khi xảy ra. Phần tiếp theo tìm ra nguyên nhân.

## Khi nào nó thất bại

@eq:nlf-line chỉ đúng gần đỉnh. Phổ của cả tiếng ngân có dạng chính xác
$$ a(f) = \frac{a_0 \Gamma f_0}{\sqrt{\left( f_0^2 + \Gamma^2/4 - f^2 \right)^2 + \Gamma^2 f^2}} , $$
hơi lệch về một phía. Phép kiểm `TestGlassExact` tạo lại phổ mà không có tiếng ồn của căn phòng. Khi đó @eq:nlf-line đặt tâm ở 783,92 Hz, còn dạng chính xác tìm ra 784,000 Hz. Trên phổ có nhiễu, dạng chính xác cho $783.94 \pm 0.05$ Hz. Vậy mô hình làm mất 0,08 Hz, và nhiễu gây ra phần còn lại. Độ lệch nhỏ, nhưng lớn hơn độ bất định, và phần dư không để lộ nó. Một phép khớp có thể vừa chính xác vừa sai.

Chiếc ly cầm ở chân làm phương pháp hỏng hẳn. Tiếng ngân của nó kéo dài $\tau = 0.398$ s, lâu hơn khối 0,341 s. Độ rộng 0,80 Hz của nó chưa tới một phần ba ô. Đỉnh trong ô (c) của @fig:nlf-lab-spectrum chỉ rộng một hay hai ô, và hình dạng của nó do khối quyết định, không phải do chiếc ly. `TestGlassFree` khớp nó từ ô cao nhất. LM dùng hết 1000 bước: độ rộng giảm xuống dưới 0,01 Hz và chiều cao leo quá 38 000. Khi $\Gamma$ nhỏ hơn nhiều so với khoảng cách tới các ô gần nhất, @eq:nlf-line ở đó gần bằng $a_0\Gamma/(2|f - f_0|)$. Biểu thức đó chỉ phụ thuộc tích $a_0\Gamma$, nên phép khớp có thể thu nhỏ $\Gamma$ và phóng to $a_0$ mãi mãi.

Vậy một phổ chỉ đo được độ rộng khi độ rộng trải qua nhiều ô, tức là cần một khối dài gấp nhiều lần tiếng ngân. Với một chiếc ly để tự do, điều đó nghĩa là nhiều giây âm thanh. Cách khác là khớp tiếng ngân theo thời gian, như thí nghiệm của F2 đã làm với mức âm (@lab:gof-ringing-glass).

::: check chk:nlf-glass
1. Một chiếc ly ngân ở 880 Hz với $\Gamma = 8$ Hz. Hệ số $Q$ và thời gian tắt $\tau$ của nó là bao nhiêu?
2. Điện thoại lấy các khối 8192 mẫu ở 48 000 mẫu mỗi giây. Các ô của nó cách nhau bao xa, và nó có đo được độ rộng của chiếc ly ở câu 1 không?
3. Vì sao phép khớp chiếc ly cầm ở bầu cần nhân ma trận hiệp phương sai với $s^2$, còn đường cộng hưởng của @sec:nlf-covariance thì không?
:::
