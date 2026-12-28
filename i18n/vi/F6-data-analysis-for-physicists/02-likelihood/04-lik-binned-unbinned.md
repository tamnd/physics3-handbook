---
title: Biểu đồ tần số và từng sự kiện
source: content/F6-data-analysis-for-physicists/02-likelihood/04-lik-binned-unbinned.md
source_hash: "3ae09ac6"
translator: agent:m1ch08
reviewed_by: ""
---

Hai mươi tám sự kiện của @fig:lik-opening chứa một đỉnh và một phông, trộn lẫn vào nhau. Không sự kiện nào cho biết nó thuộc về phần nào. Liệu ta vẫn tìm được vị trí của đỉnh và phần sự kiện của nó, mà không cần xếp các sự kiện vào khoảng trước không?

## Từ các khoảng đến từng sự kiện

@sec:lik-least-squares đã khớp một biểu đồ tần số bằng hàm hợp lí Poisson. Mỗi khoảng $j$ chứa một số đếm $k_j$, và mô hình dự đoán giá trị trung bình $\nu_j(\theta)$ của nó. Logarit hàm hợp lí là tổng theo các khoảng,
$$ \ln L(\theta) = \sum_{j} \left( k_j \ln \nu_j(\theta) - \nu_j(\theta) - \ln k_j! \right) . $$ {#eq:lik-binned}
Với $n$ sự kiện trải theo mật độ $f(m \mid \theta)$, một khoảng rộng $w$ tại khối lượng $m_j$ chờ đợi $\nu_j \approx n f(m_j \mid \theta)\, w$ sự kiện.

Bây giờ hãy làm các khoảng hẹp dần, cho đến khi mỗi khoảng chứa hoặc không sự kiện nào, hoặc một sự kiện. Một khoảng rỗng chỉ góp $-\nu_j$. Một khoảng có một sự kiện tại $m_i$ góp $\ln \nu_j - \nu_j$, trong đó $\ln \nu_j = \ln f(m_i \mid \theta) + \ln(nw)$. Mọi số hạng $-\nu_j$ cộng lại thành $-n$, tổng số sự kiện chờ đợi. Các số hạng $\ln(nw)$ cũng không phụ thuộc $\theta$. Phần còn lại phụ thuộc $\theta$ là một số hạng cho mỗi sự kiện:
$$ \ln L(\theta) = \sum_{i=1}^{n} \ln f(m_i \mid \theta) + \text{hằng số} . $$ {#eq:lik-unbinned}
Đây lại là @eq:lik-log, hàm hợp lí của từng sự kiện. Khi viết cho các sự kiện, mỗi sự kiện có một giá trị đo, và dùng không qua khoảng, nó được gọi là **hàm hợp lí không chia khoảng**. Nó giữ giá trị chính xác của mỗi khối lượng, điều mà các khoảng làm tròn về tâm của chúng. Thời gian sống ở @sec:lik-maximum đã là một phép khớp như vậy.

## Một đỉnh trên phông phẳng

Gần 125 GeV, các sự kiện đến từ hai nguồn. Một số là phân rã của hạt mới, với khối lượng trải quanh $M$ do độ phân giải của máy dò ở @sec:prb-transform. Phần còn lại là phông, mà Chương 1 coi là phẳng. Gọi $s$ là phần sự kiện thuộc về đỉnh. Khi đó mật độ của một khối lượng từ $m_\mathrm{lo} = 110$ GeV đến $m_\mathrm{hi} = 150$ GeV là
$$ f(m \mid M, s) = s\, \frac{e^{-(m - M)^2/2\sigma^2}}{\sigma\sqrt{2\pi}\, A(M)} + \frac{1 - s}{m_\mathrm{hi} - m_\mathrm{lo}} . $$ {#eq:lik-peak-bg}
Số hạng đầu là một hàm Gauss có độ rộng $\sigma = 2$ GeV, con số Chương 1 đoán cho một sự kiện gần 125 GeV. Số hạng thứ hai là phẳng. Thừa số $A(M)$ là diện tích của hàm Gauss giữa 110 và 150 GeV. Với một đỉnh gần giữa, nó bằng 1. Với một đỉnh ở 111 GeV, gần một phần ba hàm Gauss rơi ra ngoài miền, và $A = 0.691$. Thiếu $A(M)$, mật độ của một đỉnh gần mép sẽ có diện tích nhỏ hơn 1, và $\ln L$ sẽ phạt đỉnh ấy một cách không công bằng.

Có hai tham số chưa biết, $M$ và $s$, nên với mỗi giá trị của $M$, chương trình tìm $s$ làm cho $\ln L$ lớn nhất. Viết $g_i$ cho thừa số Gauss của sự kiện $i$ và $u = 1/40$ GeV⁻¹ cho thừa số phẳng. Khi đó độ dốc của $\ln L$ theo $s$ là $\sum (g_i - u)/(s g_i + (1 - s) u)$. Mỗi số hạng giảm khi $s$ tăng, nên độ dốc có nhiều nhất một nghiệm giữa 0 và 1. Nếu độ dốc đã âm ngay tại $s = 0$, phần tốt nhất là 0, và khi ấy dữ liệu không muốn có đỉnh nào ở $M$ đó.

```go file=examples/F6/higgs4l/higgs4l.go region=best
// Best returns the fraction s from 0 to 1 that makes ln L largest when the
// peak sits at M, and ln L there. The slope of ln L in s falls as s grows,
// so Newton's method finds its zero. A step that would leave the range
// where the zero must lie is replaced by the middle of that range.
func (p Model) Best(m []float64, M float64) (s, l float64) {
    peak, g := p.Peak(M), make([]float64, len(m))
    for i, x := range m {
        g[i] = peak(x)
    }
    u := 1 / (p.Hi - p.Lo)
    slope := func(s float64) (d, dd float64) {
        for _, gi := range g {
            q := (gi - u) / (s*gi + (1-s)*u)
            d += q
            dd -= q * q
        }
        return d, dd
    }
    d0, _ := slope(0)
    d1, _ := slope(1)
    switch {
    case d0 <= 0:
        s = 0
    case d1 >= 0:
        s = 1
    default:
        a, b := 0.0, 1.0
        s = 0.5
        for k := 0; k < 100; k++ {
            d, dd := slope(s)
            if d > 0 {
                a = s
            } else {
                b = s
            }
            next := s - d/dd
            if next <= a || next >= b {
                next = (a + b) / 2
            }
            done := math.Abs(next-s) < 1e-12
            s = next
            if done {
                break
            }
        }
    }
    for _, gi := range g {
        l += math.Log(s*gi + (1-s)*u)
    }
    return s, l
}
```

Phương pháp Newton của @sec:lik-maximum tìm nghiệm, và hàm giữ mỗi bước trong khoảng mà nghiệm phải nằm. Một bước định rời khoảng ấy được thay bằng điểm giữa của khoảng, nên phương pháp không thể chạy mất như trên đỉnh Z. Sau đó `Fit` dò $M$ trên một lưới bước 0,25 GeV và làm mịn đỉnh bằng phép chia vàng.

Trước khi gặp các sự kiện của CMS, chương trình gặp dữ liệu có đáp số đã biết. Phép thử rút 2800 sự kiện, một phần tư trong số đó thuộc một đỉnh ở 125 GeV:

```go file=examples/F6/higgs4l/higgs4l_test.go region=known
// A simulated spectrum of 2800 events, a quarter of them in a peak at
// 125 GeV: the fit finds the peak and the fraction within their scatter.
func TestKnownPeak(t *testing.T) {
    p := Model{110, 150, 2}
    r := rand.New(rand.NewPCG(1, 125))
    m := p.Draw(2800, 125, 0.25, r)
    M, s, lo, hi := p.Fit(m)
    t.Logf("M = %.3f from %.3f to %.3f, s = %.4f", M, lo, hi, s)
    near(t, "peak position", M, 125, 3*(hi-lo)/2)
    // the 700 events of the peak alone would give 2/sqrt(700) = 0.076 GeV;
    // the background under the peak widens the interval
    if w := (hi - lo) / 2; w < 2/math.Sqrt(700) || w > 2*2/math.Sqrt(700) {
        t.Errorf("half width of the interval %.4f GeV", w)
    }
    near(t, "fraction in the peak", s, 0.25, 3*math.Sqrt(0.25*0.75/2800))
}
```

Phép khớp cho $\hat M = 124.957$ GeV và $\hat s = 0.2489$. Cả hai đều nằm trong độ tản mát của chúng quanh giá trị thật 125 GeV và 0,25.

## Đỉnh của các sự kiện CMS

::: example ex:lik-cms-peak (Đỉnh gần 125 GeV không qua khoảng)
Khớp @eq:lik-peak-bg với 28 sự kiện từ 110 đến 150 GeV, với $\sigma = 2$ GeV. Hãy tìm $\hat M$, $\hat s$ và số sự kiện trong đỉnh.

*Ước lượng.* Cửa sổ của Chương 1, từ 121 đến 130 GeV, chứa 12 sự kiện trên một phông 4,2. Vậy khoảng 8 trong 28 sự kiện thuộc về đỉnh, tức một phần gần 0,3. Trung bình của chúng là 125,22 GeV, và đỉnh hẳn nằm gần đó.

*Giải.* Hàm `Fit` cho $\hat M = 124.64$ GeV và $\hat s = 0.253$. Đỉnh chứa $0.253 \times 28 = 7.1$ sự kiện, và phông chứa 20,9 sự kiện còn lại.

*Kiểm tra.* Phông 20,9 sự kiện trên 40 GeV là 0,52 sự kiện mỗi GeV. Các dải biên của Chương 1 cho 14 sự kiện trong 30 GeV, tức 0,47 mỗi GeV. Hai con số khớp nhau trong độ tản mát của số sự kiện ít ỏi như vậy.
:::

Phép khớp đã dời đỉnh xuống 0,6 GeV dưới trung bình của cửa sổ. Trung bình cho mỗi sự kiện trong 12 sự kiện của cửa sổ cùng một trọng số, kể cả phông. Phép khớp cân mỗi sự kiện theo mức đỉnh giải thích nó tốt hơn phông bao nhiêu. Các sự kiện xa $M$ chủ yếu được tính là phông.

Hình (a) của @fig:lik-unbinned cho $\ln L$ tại $s$ tốt nhất với mỗi $M$, và nó có một đỉnh rõ. Từ 130 đến 140 GeV, $s$ tốt nhất bằng 0, và đường cong nằm phẳng ở $-3,13$, mức của một mô hình không có đỉnh nào. Vậy đỉnh nâng $\ln L$ lên 3,13. Chương 7 hỏi một phông phẳng đơn thuần cho được chừng ấy thường đến mức nào.

::: figure fig:lik-unbinned {fig=f6-02-unbinned width=1}
Phép khớp một đỉnh Gauss rộng 2 GeV trên phông phẳng với 28 sự kiện CMS từ 110 đến 150 GeV. (a) $\ln L$ tại phần $s$ tốt nhất với mỗi vị trí đỉnh $M$, trừ đi giá trị ở đỉnh. Đỉnh nằm ở 124,64 GeV. Nơi $s$ tốt nhất bằng 0, đường cong nằm trên mức nét đứt của trường hợp không có đỉnh, thấp hơn đỉnh 3,13. (b) Cùng phép khớp ấy làm với các số đếm trong khoảng rộng $w$, theo @eq:lik-binned, so với 124,64 GeV của phép khớp không chia khoảng.
:::

Các khoảng làm mất gì? Hình (b) của @fig:lik-unbinned lặp lại phép khớp bằng @eq:lik-binned, với các khoảng có nhiều độ rộng khác nhau, bắt đầu từ 110 GeV:

| Độ rộng khoảng (GeV) | 0,5 | 1 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $\hat M$ (GeV) | 124,59 | 124,98 | 124,79 | 123,13 | 125,76 |

Các khoảng rộng đến 2 GeV cho kết quả cách phép khớp không chia khoảng không quá 0,35 GeV. Các khoảng 4 và 5 GeV rộng hơn đỉnh, và kết quả nhảy hơn 1 GeV tùy theo độ rộng được chọn. Phép khớp không chia khoảng không có độ rộng nào để chọn.

## Khi nào nó thất bại

Mật độ phải có diện tích 1 trên miền với mọi giá trị của tham số. Quên một thừa số như $A(M)$, và phép khớp bị kéo về phía những giá trị mà diện tích lớn nhất. Một phép thử lấy tích phân số của mật độ sẽ bắt được lỗi này, và gói có một phép thử như vậy, `TestDensity`.

Phép khớp không chia khoảng tốn một số hạng cho mỗi sự kiện ở mỗi bước. Với 28 sự kiện, chẳng đáng là bao, nhưng với hàng triệu sự kiện, các khoảng nhanh hơn nhiều, và khoảng hẹp mất rất ít.

Hàm hợp lí không chia khoảng tìm các tham số tốt nhất của một mô hình. Nó không cho biết mô hình có hợp với dữ liệu hay không, vì không có số đếm theo khoảng nào để so. Vẽ các sự kiện chồng lên đường cong đã khớp là phép kiểm tra đầu tiên. Chương 7 đưa ra các phép kiểm định.

Bản thân phông phẳng cũng là một phỏng đoán. Phông bốn lepton từ các cặp boson Z tăng chậm theo khối lượng. Một hình dạng phông sai sẽ làm dời đỉnh, và bài thực hành ở @sec:lik-higgs-lab thử các miền khác để xem dời bao nhiêu.

::: check chk:lik-binned-unbinned
1. Một biểu đồ tần số có các khoảng hẹp đến mức mỗi khoảng chứa 0 hoặc 1 sự kiện. Những số hạng nào của @eq:lik-binned phụ thuộc tham số?
2. Tại $M = 113$ GeV, diện tích $A(M)$ bằng 0,933. Phần nào của hàm Gauss nằm dưới 110 GeV?
3. Tại một $M$ nào đó, độ dốc của $\ln L$ theo $s$ âm tại $s = 0$. $s$ tốt nhất ở đó là bao nhiêu, và điều đó có nghĩa gì?
:::
