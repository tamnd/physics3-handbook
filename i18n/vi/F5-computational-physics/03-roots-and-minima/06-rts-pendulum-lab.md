---
title: "Thực hành: góc của một vật treo"
source: content/F5-computational-physics/03-roots-and-minima/06-rts-pendulum-lab.md
source_hash: "de166bdd"
translator: agent
reviewed_by: ""
---

Một vật nặng treo trên một sợi dây. Một sợi dây thứ hai vắt qua một ròng rọc, đầu kia treo một vật nặng thứ hai, kéo vật thứ nhất sang ngang. Sợi dây thứ nhất dừng lại ở góc nào? Điều kiện cân bằng lực cho một phương trình không có lời giải dạng đóng, nên góc đó là một nghiệm. Bài thực hành này dự đoán góc bằng `Safe` rồi so với các số đọc. Các số đọc in ở đây là số đọc mô phỏng, không phải số đo thật: chương trình cộng một sai số ngẫu nhiên cỡ 1° vào các góc dự đoán. Nếu tự làm với dụng cụ của mình, hãy thay chúng bằng các số đọc của bạn.

::: lab lab:rts-hanging-weight (Góc của một vật treo) {kind=home kit=kitchen}
*Mục tiêu.* Dự đoán góc của một vật treo bị kéo sang ngang qua một ròng rọc, như một nghiệm của điều kiện cân bằng mômen. So sánh dự đoán với các số đọc ứng với năm vật kéo, và với quy tắc $\tan\theta = M/m$ của một lực kéo nằm ngang.

*Dụng cụ.* Một sợi dây mảnh dài khoảng $1{,}5$ m. Một vật nặng khoảng 200 g, chẳng hạn một túi tiền xu hoặc một chai nước nhỏ. Năm vật kéo từ 50 đến 250 g. Một ròng rọc nhỏ, hoặc một thanh tròn trơn, gắn cố định ngang tầm điểm treo và cách điểm treo khoảng $0{,}8$ m. Một cân nhà bếp đọc tới 1 g, một thước dây, và một thước đo góc hoặc ứng dụng đo góc của điện thoại.

*Các bước.*

1. Cân vật treo $m$ và từng vật kéo $M$ tới 1 g. Cố định điểm treo O và ròng rọc P ở cùng độ cao, cách nhau một khoảng $d$, và đo $d$ tới 2 mm.
2. Treo $m$ vào O bằng một sợi dây dài $l$, khoảng $0{,}5$ m, đo tới 2 mm từ O đến nút buộc. Buộc sợi dây thứ hai vào nút, vắt nó qua ròng rọc và treo $M$ vào đầu dây.
3. Để vật đứng yên. Gõ nhẹ vào giá đỡ, rồi đọc góc của sợi dây thứ nhất so với phương thẳng đứng tới $0{,}5°$.
4. Nâng $m$ lên một chút rồi để nó tự dừng từ phía trên, sau đó đẩy nó một chút rồi để nó tự dừng từ phía dưới. Đọc góc mỗi lần. Nếu hai số đọc khác nhau thì ròng rọc có ma sát; hãy lấy trung bình của chúng.
5. Lặp lại các bước 3 và 4 với năm vật kéo.
6. Tính các góc dự đoán bằng `HangAngle`, rồi so sánh chúng với các số đọc của bạn và với $\arctan(M/m)$.

::: safety
Giữ mọi quả nặng dưới 300 g, và đặt bộ dụng cụ phía trên mặt bàn hoặc một chiếc khăn, không phía trên bàn chân. Cố định chắc ròng rọc hoặc thanh tròn bằng kẹp hay băng dính trước khi treo quả nặng lên. Dùng sợi dây chịu được ít nhất 2 kg. Nếu dùng chai nước, hãy vặn chặt nắp và để chai xa điện thoại và ổ điện.
:::
:::

## Điều kiện cân bằng

Đặt O tại gốc toạ độ và gọi $\theta$ là góc giữa sợi dây thứ nhất và phương thẳng đứng hướng xuống (@fig:rts-hang (a)). Khi đó vật nằm tại $W = (l\sin\theta, -l\cos\theta)$, còn ròng rọc tại $P = (d, 0)$. Có ba lực tác dụng lên vật: trọng lượng $mg$ của nó, lực căng của sợi dây thứ nhất và lực căng của sợi dây thứ hai. Một sợi dây nhẹ vắt qua một ròng rọc trơn có cùng lực căng $Mg$ trên suốt chiều dài. Vậy sợi dây thứ hai kéo vật về phía P với lực $Mg$.

Lấy mômen đối với O, để lực căng của sợi dây thứ nhất không có mặt: lực này hướng vào O. Trọng lượng $mg$ hướng xuống, cách O một khoảng nằm ngang $l\sin\theta$, nên có mômen $mgl\sin\theta$. Lực kéo về phía P có hướng của $P - W = (d - l\sin\theta,\ l\cos\theta)$, với độ dài

$$ s(\theta) = \sqrt{d^2 - 2dl\sin\theta + l^2}. $$

Mômen của lực kéo bằng $Mg$ nhân với tích có hướng của $W$ và vectơ đơn vị hướng về P. Tích có hướng đó bằng $\bigl[l\sin\theta \cdot l\cos\theta + l\cos\theta\,(d - l\sin\theta)\bigr]/s = ld\cos\theta/s$. Hai mômen cân bằng khi

$$ m\sin\theta \, s(\theta) = M d\cos\theta. $$ {#eq:rts-hang}

Bình phương hai vế sẽ cho một phương trình bậc bốn theo $\sin\theta$, nên dùng một thuật toán tìm nghiệm là con đường đơn giản hơn. Tại $\theta = 0$, vế trái trừ vế phải bằng $-Md < 0$. Tại $\theta = \pi/2$, hiệu đó bằng $m\lvert d - l\rvert > 0$, miễn là $d \ne l$. Vậy $[0, \pi/2]$ là một khoảng chứa nghiệm.

```go file=examples/F5/roots/physics.go region=hang
// HangAngle returns the angle θ from the vertical of a weight of mass m on a
// string of length l from a point O, pulled by a second string that runs to a
// small pulley at the height of O, a distance d from it, and carries a weight
// of mass mm. The torques about O balance when
//
// m sin θ · s(θ) = mm · d cos θ,   s(θ) = √(d² - 2dl sin θ + l²),
//
// with s the length of string from the weight to the pulley. For d ≠ l the
// two sides differ in sign at θ = 0 and θ = π/2, and Safe finds the root
// between.
func HangAngle(m, l, mm, d float64) (float64, int, error) {
    f := func(t float64) float64 {
        s := math.Sqrt(d*d - 2*d*l*math.Sin(t) + l*l)
        return m*math.Sin(t)*s - mm*d*math.Cos(t)
    }
    return Safe(f, 0, math.Pi/2, 1e-12)
}
```

Nếu ròng rọc ở rất xa, $s/d$ sẽ tiến tới 1 và @eq:rts-hang trở thành $\tan\theta = M/m$, quy tắc của một lực kéo nằm ngang. Khi ròng rọc cách $0{,}8$ m, có hai điều thay đổi. Sợi dây thứ hai đi chếch lên về phía P và đỡ một phần trọng lượng. Ngoài ra $s$ khác $d$. Khi lực kéo nhỏ, $s > d$, và góc nhỏ hơn một chút so với quy tắc. Khi $\sin\theta > l/(2d)$, ở đây là trên $18{,}2°$, ta có $s < d$ và góc lớn hơn.

## Dự đoán và số đọc

Lấy $m = 200$ g, $l = 0{,}500$ m và $d = 0{,}800$ m. Chương trình in ra góc dự đoán, quy tắc của lực kéo nằm ngang và số đọc ứng với mỗi $M$. Sau đó nó thay đổi từng đại lượng đầu vào một lượng bằng độ bất định của đại lượng đó, rồi in ra góc ứng với $M = 100$ g dịch đi bao nhiêu:

```go file=examples/F5/roots/physics_test.go region=hangexample
func ExampleHangAngle() {
    deg := 180 / math.Pi
    for i, mm := range labMasses {
        th, _, _ := HangAngle(labM, labL, mm, labD)
        flat := math.Atan(mm/labM) * deg // a horizontal pull
        fmt.Printf("M = %3.0f g: %7.4f° (tan = M/m: %6.3f°), reading %4.1f°\n", mm*1e3, th*deg, flat, labReadings[i])
    }
    // how the angle at M = 100 g moves with each input
    th, _, _ := HangAngle(labM, labL, 0.1, labD)
    for _, p := range []struct {
        name        string
        m, l, mm, d float64
    }{{"m + 1 g", labM + 0.001, labL, 0.1, labD}, {"M + 1 g", labM, labL, 0.101, labD},
        {"l + 2 mm", labM, labL + 0.002, 0.1, labD}, {"d + 2 mm", labM, labL, 0.1, labD + 0.002}} {
        t2, _, _ := HangAngle(p.m, p.l, p.mm, p.d)
        fmt.Printf("%-9s %+8.4f°\n", p.name, (t2-th)*deg)
    }
    // Output:
    // M =  50 g: 13.4019° (tan = M/m: 14.036°), reading 14.0°
    // M = 100 g: 29.6338° (tan = M/m: 26.565°), reading 29.5°
    // M = 150 g: 47.6805° (tan = M/m: 36.870°), reading 49.0°
    // M = 200 g: 61.6924° (tan = M/m: 45.000°), reading 63.0°
    // M = 250 g: 69.4129° (tan = M/m: 51.340°), reading 68.5°
    // m + 1 g    -0.1755°
    // M + 1 g    +0.3534°
    // l + 2 mm   -0.0151°
    // d + 2 mm   +0.0092°
}
```

Các số đọc ở cột cuối là số đọc mô phỏng. `TestLabReadings` cộng vào mỗi góc dự đoán một sai số phân bố chuẩn với độ lệch chuẩn 1° và làm tròn tới $0{,}5°$. Bộ sinh số của nó có hạt giống cố định, nên các số đọc giống nhau ở mọi lần chạy. Chúng thay cho các số đọc của bước 3 cho tới khi bạn tự đo.

::: figure fig:rts-hang {fig=f5-03-hang width=1}
Vật treo. (a) Vật $m$ treo vào O bằng một sợi dây dài $l$. Vật $M$ kéo nó qua ròng rọc P, cách O một khoảng $d$ ở cùng độ cao. $\theta$ là góc của sợi dây thứ nhất so với phương thẳng đứng. (b) Góc theo vật kéo $M$, với $m = 200$ g, $l = 0{,}500$ m và $d = 0{,}800$ m. Đường màu nhấn: nghiệm của @eq:rts-hang. Đường nét đứt: $\tan\theta = M/m$, một lực kéo nằm ngang. Các chấm rỗng: số đọc mô phỏng, tức góc dự đoán cộng một sai số ngẫu nhiên do chương trình thêm vào. Sai số đọc 1° nhỏ hơn kích thước của chấm.
:::

Các số đọc lệch khỏi các nghiệm $0{,}60°$; $-0{,}13°$; $1{,}32°$; $1{,}31°$ và $-0{,}91°$. Căn quân phương của các độ lệch là $0{,}97°$, gần với 1° của sai số đọc. Quy tắc $\tan\theta = M/m$ lệch khỏi các số đọc tới $18{,}0°$, vượt xa sai số đó (@fig:rts-hang (b)).

## Nghiệm dịch chuyển theo các đại lượng đầu vào

Mỗi đại lượng đầu vào của @eq:rts-hang có một độ bất định, và nghiệm dịch chuyển theo nó. Viết điều kiện cân bằng dưới dạng $F(\theta; p) = 0$ với một đại lượng đầu vào $p$. Một thay đổi nhỏ $\delta p$ làm nghiệm dịch đi $\delta\theta$ với $F_\theta\,\delta\theta + F_p\,\delta p = 0$, cũng chính là đường tiếp tuyến như trong phương pháp Newton:

$$ \delta\theta = -\frac{\partial F/\partial p}{\partial F/\partial \theta}\, \delta p. $$ {#eq:rts-root-shift}

Với $M = 100$ g, nghiệm là $\theta = 29{,}6338°$, tại đó $s = 0{,}703162$ m và $\partial F/\partial\theta = 0{,}112897$ kg m. Đại lượng $M$ có mặt dưới dạng $-Md\cos\theta$, nên $\partial F/\partial M = -d\cos\theta = -0{,}695363$ m. Khi đó @eq:rts-root-shift cho $\delta\theta/\delta M = 0{,}695363/0{,}112897 = 6{,}1592$ rad/kg, tức $0{,}3529°$ cho mỗi gam. Giải lại với $M + 1$ g cho $0{,}3534°$, giá trị này còn chứa cả độ cong nhỏ.

Lấy 1 g của cân và 2 mm của thước dây làm độ bất định chuẩn, độc lập với nhau. Khi đó các độ dịch của chương trình cho độ bất định chuẩn của góc dự đoán tại $M = 100$ g:

$$ u(\theta) = \sqrt{0.1755^2 + 0.3534^2 + 0.0151^2 + 0.0092^2}\ ° = 0.395°. $$

Các khối lượng chiếm phần lớn, còn các độ dài hầu như không đáng kể. Với sai số đọc 1°, hiệu giữa một số đọc và nghiệm có độ bất định chuẩn $\sqrt{1^2 + 0{,}395^2}° = 1{,}075°$.

Sai số của hai khối lượng không nhất thiết độc lập. Một chiếc cân đọc cao hơn 1 phần trăm làm cả hai khối lượng lớn hơn 1 phần trăm. Khi đó @eq:rts-hang không đổi, vì chỉ có tỉ số $M/m$ xuất hiện, và `TestHangScale` xác nhận rằng góc không dịch chuyển. Vậy sai số của hệ số thang đo triệt tiêu, chỉ còn lại các sai số độc lập của từng lần đọc cân.

## Bài thực hành cho thấy gì

Góc là nghiệm của một hàm trơn, với khoảng chứa nghiệm do vật lí cho, và `Safe` tìm ra nó sau 5 đến 19 lần tính. Tiếp tuyến của phương pháp Newton làm thêm một việc ở đây: @eq:rts-root-shift cho biết nghiệm dịch đi bao xa khi một đại lượng đầu vào thay đổi. Một quy tắc đơn giản như $\tan\theta = M/m$ có thể chỉ đúng trong một giới hạn, ở đây là khi ròng rọc ở rất xa. Với ròng rọc cách $0{,}8$ m, các số đọc đi theo nghiệm của điều kiện cân bằng đầy đủ.
