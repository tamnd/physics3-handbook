---
title: Những đại lượng tính từ dữ liệu
source: content/F6-data-analysis-for-physicists/01-probability-for-data/05-prb-transform.md
source_hash: "59833025"
translator: agent:m1ch08
reviewed_by: ""
---

Các tệp của CMS không đo khối lượng. Với mỗi lepton, chúng cho một năng lượng và ba thành phần động lượng. Khối lượng của bốn lepton được tính từ 16 con số đó. Nó được tính ra sao, và sắc nét đến đâu?

## Khối lượng của bốn lepton

Một hạt phân rã khi đứng yên trao toàn bộ năng lượng nghỉ cho các sản phẩm của nó. Năng lượng của chúng cộng lại bằng $mc^2$, và động lượng của chúng triệt tiêu nhau. Nhìn từ một hệ quy chiếu chuyển động, các năng lượng lớn hơn và các động lượng không còn triệt tiêu. Có một tổ hợp của chúng giữ nguyên trong mọi hệ quy chiếu. Tính bằng GeV, với mỗi động lượng viết dưới dạng $pc$, khối lượng của bốn lepton là
$$ m_{4\ell}^2 = \Big(\sum_{i=1}^{4} E_i\Big)^2 - \Big|\sum_{i=1}^{4} \mathbf{p}_i\Big|^2 , $$ {#eq:prb-mass}
trong đó $E_i$ là năng lượng của lepton $i$ và $\mathbf{p}_i$ là động lượng của nó. Tập sách về thuyết tương đối hẹp, R1, chỉ ra vì sao tổ hợp này không phụ thuộc vào hệ quy chiếu. Ở đây ta dùng nó như một công thức: cộng các năng lượng, cộng các động lượng như những vectơ, bình phương, rồi trừ.

::: example ex:prb-one-event (Khối lượng của một sự kiện)
Sự kiện 1203594102 của lượt chạy 199319, ghi năm 2012, có bốn muon. Khối lượng của chúng là bao nhiêu?

*Ước lượng.* Sự kiện nằm trong cửa sổ từ 121 đến 130 GeV, nên hãy chờ một khối lượng gần 125 GeV.

*Giải.* Bốn năng lượng cộng lại được 141,85 GeV. Các động lượng cộng lại được $(-12.01, 15.87, -63.36)$ GeV. Bình phương của tổng năng lượng là $141.85^2 = 20\,121$. Bình phương của tổng động lượng là $12.01^2 + 15.87^2 + 63.36^2 = 4410$. Theo @eq:prb-mass, $m_{4\ell} = \sqrt{20\,121 - 4410} = \sqrt{15\,711} = 125.34$ GeV.

*Kiểm tra.* Các tệp in 125,34 GeV cho sự kiện này ở cột `M`. Tổng động lượng 66,4 GeV khác không: hạt đã phân rã đang chuyển động, chủ yếu dọc theo chùm tia.
:::

::: figure fig:prb-four-momenta {fig=f6-01-four-momenta width=0.6}
Các động lượng ngang, $p_x$ và $p_y$ tính bằng GeV, của bốn muon trong @ex:prb-one-event, vẽ bằng các mũi tên đánh số 1 đến 4. Mũi tên màu nhấn là tổng của chúng, $(-12.0, 15.9)$ GeV.
:::

@fig:prb-four-momenta cho thấy bốn động lượng theo phương ngang chùm tia. Chúng chỉ về mọi hướng, và phần lớn triệt tiêu nhau. Động lượng lớn dọc theo $z$, trục của chùm tia, là chuyện thường ở LHC. Các proton va chạm qua những thành phần bên trong chúng, và động lượng dọc chùm tia của các thành phần ấy không bằng nhau.

Hàm `Mass` làm đúng việc đó cho một số lepton bất kì:

```go file=examples/F6/fourlep/fourlep.go region=mass
// Lepton is a lepton as the files give it: its type, its energy and the
// three components of its momentum, in GeV.
type Lepton struct {
    PID           int // 11 an electron, 13 a muon, negative for the antiparticle
    E, Px, Py, Pz float64
}

// Mass returns the mass of the leptons together: the square root of the
// square of their total energy less the square of their total momentum.
func Mass(ls ...Lepton) float64 {
    var e, px, py, pz float64
    for _, l := range ls {
        e, px, py, pz = e+l.E, px+l.Px, py+l.Py, pz+l.Pz
    }
    return math.Sqrt(max(e*e-px*px-py*py-pz*pz, 0))
}
```

Phép kiểm thử của nó là một phân rã có đáp số đã biết. Một hạt có khối lượng 91,19 GeV phân rã khi đứng yên thành hai lepton bay ngược chiều nhau theo một hướng ngẫu nhiên. Phép kiểm thử nhìn cặp lepton từ 1000 hệ quy chiếu, mỗi hệ chuyển động dọc theo $z$ với tốc độ tới $0.99c$. Mọi năng lượng và động lượng đều thay đổi, nhưng lần nào `Mass` cũng cho 91,19 GeV, sai khác dưới $10^{-9}$ GeV. Trên 278 sự kiện thật, nó khớp với cột `M` trong phạm vi 0,01 GeV.

## Mật độ của một hàm

Một đại lượng tính ra có phân bố riêng của nó. Giả sử $x$ có mật độ $f_x(x)$, và $y = g(x)$ luôn tăng hoặc luôn giảm. Các giá trị của $x$ trong một khoảng nhỏ $\mathrm{d}x$ đi tới các giá trị của $y$ trong một khoảng $\mathrm{d}y$. Xác suất trong hai khoảng là như nhau: $f_y(y)\,|\mathrm{d}y| = f_x(x)\,|\mathrm{d}x|$. Chia cho $|\mathrm{d}y|$,
$$ f_y(y) = \frac{f_x(x)}{|\mathrm{d}y/\mathrm{d}x|} , \qquad y = g(x) . $$ {#eq:prb-density-change}
Ở chỗ $g$ kéo giãn trục, mật độ thưa đi. Ở chỗ $g$ nén trục lại, mật độ dồn lên.

Một ví dụ ngắn cho ta hình dạng của một cộng hưởng. Cho $\varphi$ phân bố đều từ $-\pi/2$ đến $\pi/2$, với mật độ $1/\pi$. Đặt $m = M + (\Gamma/2)\tan\varphi$, với hai hằng số $M$ và $\Gamma$. Khi đó $\mathrm{d}m/\mathrm{d}\varphi = (\Gamma/2)(1 + \tan^2\varphi)$. Viết $\tan\varphi = 2(m - M)/\Gamma$ và dùng @eq:prb-density-change:
$$ f(m) = \frac{1/\pi}{(\Gamma/2)\,[1 + 4(m - M)^2/\Gamma^2]} = \frac{\Gamma/(2\pi)}{(m - M)^2 + \Gamma^2/4} . $$ {#eq:prb-breit-wigner}
Đây là hình dạng Breit-Wigner của một cộng hưởng, tức phân bố Cauchy của @sec:dis-clt. Nó đạt đỉnh tại $M$, và giảm còn một nửa đỉnh tại $M \pm \Gamma/2$, nên $\Gamma$ là độ rộng toàn phần tại nửa cực đại. Đọc theo chiều ngược lại, quy tắc biến các số ngẫu nhiên phân bố đều thành các số Breit-Wigner. Đó là phương pháp nghịch đảo của F5, và các phép kiểm thử dưới đây dùng nó.

## Độ rộng của đỉnh Z

Khối lượng của một hạt không bền tuân theo @eq:prb-breit-wigner. Với boson Z, $M = 91.1876$ GeV và $\Gamma = 2.4955$ GeV [@navas2024]. Máy dò thêm vào độ tán xạ của riêng nó, vì mọi năng lượng và động lượng đều được đo với một sai số. Độ phân tán của giá trị đo quanh giá trị thật do máy dò gây ra là **độ phân giải của máy dò**. Ở đây ta coi nó là một phân bố Gauss có độ lệch chuẩn $\sigma_\mathrm{det}$.

Các tệp của CMS có 47 sự kiện từ 80 đến 100 GeV. Độ lệch chuẩn của chúng là 3,35 GeV. Con số đó bị mấy sự kiện ở xa kéo lên, vì phân bố Breit-Wigner có đuôi dày. Nếu không có cửa sổ, phương sai của nó thậm chí là vô hạn (@sec:dis-clt). Vì vậy ta dùng độ lệch chuẩn bền vững của @sec:prb-gaussian, bằng $\sigma_\mathrm{r} = 2.49$ GeV:

```go file=examples/F6/fourlep/fourlep.go region=robust
// RobustSigma returns 1.4826 times the median of the absolute deviations
// from the median. For a Gaussian it is the standard deviation, and a few
// far values do not move it.
func RobustSigma(x []float64) float64 {
    med := median(x)
    d := make([]float64, len(x))
    for i, v := range x {
        d[i] = math.Abs(v - med)
    }
    return 1.4826 * median(d)
}
```

Độ phân giải nào cho 2,49 GeV? Các độ rộng của phân bố Breit-Wigner không cộng theo cầu phương, vì nó không có phương sai để cộng. Vì vậy phép kiểm thử dùng mô phỏng. Nó rút các khối lượng Breit-Wigner bằng phương pháp nghịch đảo, thêm một độ tán xạ Gauss, giữ các sự kiện từ 80 đến 100 GeV và lấy độ lệch chuẩn bền vững của chúng. Riêng vạch tự nhiên cho 1,63 GeV. Với $\sigma_\mathrm{det} = 1.5$ GeV, kết quả là 2,47 GeV, gần với dữ liệu. Cộng theo cầu phương sẽ cho $\sqrt{1.63^2 + 1.5^2} = 2.22$ GeV.

::: figure fig:prb-z-peak {fig=f6-01-z-peak width=1}
47 sự kiện từ 80 đến 100 GeV theo các khoảng 2 GeV. Đường cong nét đứt là vạch tự nhiên của Z, một phân bố Breit-Wigner có độ rộng 2,4955 GeV, nhân cho khớp 47 sự kiện. Đường cong liền là cùng vạch ấy bị nhoè bởi một phân bố Gauss 1,5 GeV. Các cột bám theo vạch bị nhoè, vạch này rộng hơn và thấp hơn vạch tự nhiên.
:::

Con số 1,5 GeV chắc chắn đến đâu? Bốn mươi bảy sự kiện là ít. Phép kiểm thử rút 4000 bộ, mỗi bộ 47 sự kiện bị nhoè, và độ lệch chuẩn bền vững của chúng dao động 0,45 GeV. Vậy dữ liệu cho $\sigma_\mathrm{r} = 2.49 \pm 0.45$ GeV, và độ phân giải nằm trong khoảng chừng 0,9 đến 2,1 GeV. Đó là 1,6 phần trăm của khối lượng, với biên rộng. Bài báo phát hiện của CMS nêu độ phân giải từ 1 đến 2 phần trăm cho bốn lepton [@chatrchyan2012]. @fig:prb-z-peak cho thấy vì sao độ phân giải quan trọng: đỉnh đo được thấp hơn và rộng hơn đỉnh tự nhiên.

## Khi nào nó thất bại

@eq:prb-density-change cần một hàm $g$ luôn tăng hoặc luôn giảm. Nếu nhiều giá trị của $x$ cho cùng một $y$, các phần đóng góp của chúng cộng lại. Một hàm của hai biến trở lên, như $m_{4\ell}$ của 16 con số, không có quy tắc ngắn như vậy. Khi đó ta mô phỏng, như phép kiểm thử đỉnh Z đã làm.

Ước lượng độ phân giải giả định một độ tán xạ Gauss chung cho mọi sự kiện. Electron được đo kém hơn muon, và một lepton bức xạ một photon thì mất năng lượng. Điều đó tạo một đuôi ở phía thấp của đỉnh, thứ mà phân bố Gauss không có. Với 47 sự kiện, ta không thấy được những chi tiết như thế. Dùng cùng độ rộng ấy gần 125 GeV chỉ là phỏng đoán, vì độ phân giải tăng theo năng lượng.

::: check chk:prb-transform
1. Hai photon có năng lượng 60 và 65 GeV và động lượng $(60, 0, 0)$ và $(-65, 0, 0)$ GeV. Khối lượng của chúng là bao nhiêu?
2. Biến $x$ phân bố đều từ 0 đến 1, và $y = x^2$. Mật độ của $y$ tại $y = 0.25$ là bao nhiêu?
3. Vì sao độ lệch chuẩn của các sự kiện Z phóng đại độ rộng của đỉnh?
:::
