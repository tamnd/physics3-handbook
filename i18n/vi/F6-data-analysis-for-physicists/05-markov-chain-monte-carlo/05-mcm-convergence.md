---
title: Chuỗi đã hội tụ chưa?
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/05-mcm-convergence.md
source_hash: "3a522a00"
translator: agent:m1ch08
reviewed_by: ""
---

Một chuỗi chỉ cho một mẫu của hậu nghiệm sau khi nó đã quên điểm xuất phát và đã ghé qua mọi vùng đáng kể. Không có gì trong kết quả cho biết điều đó đã xảy ra lúc nào. Mục này chạy các chuỗi trên một hậu nghiệm có những đỉnh giả. Nó hỏi một vết cho biết được gì, nhiều chuỗi cho biết được gì, và thống kê $\hat R$ của Gelman và Rubin cho biết được gì.

## Một hậu nghiệm có những đỉnh giả

Chương 3 đã khớp một hình sin tắt dần, $A e^{-t} \cos(2\pi f t)$, với 61 số đo có độ bất định 0,05 (@sec:nlf-traps). Các giá trị thật là $A = 1$ và $f = 2$ Hz. Phương pháp Levenberg và Marquardt tìm ra chúng khi xuất phát từ $f = 1.5$ Hz, nhưng dừng ở một cực tiểu giả khi xuất phát từ 3,5 Hz. `RingPost` là hậu nghiệm của $A$ và $f$ với các tiên nghiệm phẳng, $-\chi^2/2$. Mô hình tuyến tính theo $A$, nên với mỗi $f$, giá trị $A$ tốt nhất suy ra từ một tổng có trọng số. `RingProfile` trả về $\chi^2$ ở giá trị $A$ tốt nhất ấy, và ô (a) của @fig:mcm-modes vẽ nó theo $f$. Cực tiểu thật có $\chi^2 = 64.1$ ở $f = 2.007$ Hz. Các cực tiểu giả gần 3,47 và 4,18 Hz có $\chi^2 = 2419$ và 2404. Giữa các cực tiểu, $\chi^2$ còn lên cao hơn nữa, tới các sống núi 2431 ở 3,18 Hz và 2436 ở 3,83 Hz.

Phép kiểm thử `TestRing` cho bốn chuỗi Metropolis xuất phát ở $A = 0.5$ và $f = 1.5$; 2,5; 3,5 và 4,5 Hz. Mỗi chuỗi đi 20 000 bước cỡ $(0.035, 0.0084)$, khoảng $2.38/\sqrt{2}$ lần các độ lệch chuẩn ở đỉnh thật. Hai nghìn bước đầu bị bỏ đi:

| $f$ xuất phát (Hz) | $A$ trung bình | $f$ trung bình (Hz) | $\ln p$ ở cuối | Được chấp nhận |
|---|---|---|---|---|
| 1,5 | 1,0395 | 2,0073 | $-32$ | 35,7 phần trăm |
| 2,5 | 1,0400 | 2,0074 | $-35$ | 34,9 phần trăm |
| 3,5 | 0,126 | 3,4713 | $-1210$ | 55,5 phần trăm |
| 4,5 | 0,151 | 4,1825 | $-1202$ | 54,6 phần trăm |

Hai chuỗi đầu tìm ra giá trị thật. Hai chuỗi sau ở lại trong hai cực tiểu giả suốt 20 000 bước. Hiệu của $\ln p$ gần bằng 1170, nên đỉnh thật cao gấp $e^{1170}$ lần. Để tới được đó, chuỗi xuất phát từ 3,5 Hz trước hết phải leo 5,7 đơn vị của $\ln p$ lên tới sống núi ở 3,18 Hz. Sống núi ấy cách 0,29 Hz, tức 35 bước cỡ 0,0084 Hz. Một bước đi ngẫu nhiên hiếm khi leo được một quãng dài như thế, và trong 20 000 bước chuỗi này đã không leo được. Các điểm xa nhất của nó, ở 3,34 và 3,63 Hz, chỉ cao hơn cực tiểu 2,4 và 3,2 đơn vị trên đường cong của ô (b) của @fig:mcm-modes. Chuỗi xuất phát từ 4,5 Hz gặp một sống núi cao 16 đơn vị.

::: figure fig:mcm-modes {fig=f6-05-modes width=1}
Bốn chuỗi trên hình sin tắt dần của Chương 3, với $A$ và $f$ tự do. (a) $\chi^2$ với biên độ tốt nhất cho mỗi tần số, trên một trục lôgarit. Cực tiểu thật ở $f = 2.007$ Hz với $\chi^2 = 64.1$. Các cực tiểu giả gần 3,47 và 4,18 Hz có $\chi^2$ gần 2400. Bốn tam giác đánh dấu các điểm xuất phát của các chuỗi. (b) Cũng đường cong ấy từ 3 đến 5 Hz trên một trục tuyến tính. Cực tiểu ở 3,47 Hz thấp hơn sống núi ở 3,18 Hz 11,4 và thấp hơn sống núi ở 3,83 Hz 16,8. Cực tiểu ở 4,18 Hz thấp hơn sống núi ở 3,83 Hz 32,0. Tính theo $\ln p$, đó là 5,7; 8,4 và 16 đơn vị, và vài chục đơn vị $\chi^2$ đủ giữ một chuỗi Metropolis suốt 20 000 bước. (c) Các vết của $f$, cứ mười bước lấy một, trong 20 000 bước. Các chuỗi xuất phát từ 1,5 và 2,5 Hz gặp nhau ở 2,007 Hz sau vài trăm bước. Các chuỗi xuất phát từ 3,5 và 4,5 Hz ở lại 3,47 và 4,18 Hz.
:::

Hãy nhìn vết của chuỗi xuất phát từ 3,5 Hz ở ô (c) của @fig:mcm-modes. Nó ổn định sau vài trăm bước rồi dao động đều quanh 3,47 Hz, không trôi và không bị kẹt. Nhìn riêng nó, ta tưởng đó là một chuỗi đã hội tụ. Vết kiểm tra xem một chuỗi đã ổn định chưa. Nó không kiểm tra xem chuỗi ổn định có đúng chỗ hay không.

## Nhiều chuỗi và $\hat R$

Nếu đã hội tụ, các chuỗi xuất phát từ những điểm trải khắp tiên nghiệm phải khớp nhau. Năm 1992, Gelman và Rubin biến điều đó thành một con số [@gelman1992]. Lấy $m$ chuỗi, mỗi chuỗi $n$ điểm, sau giai đoạn khởi động. Với một tham số, gọi $\bar\theta_j$ là trung bình của chuỗi $j$ và $s_j^2$ là phương sai của nó. Khi đó
$$ W = \frac{1}{m} \sum_j s_j^2 , \qquad B = \frac{n}{m - 1} \sum_j \left(\bar\theta_j - \bar\theta\right)^2 , \qquad \hat R = \sqrt{\frac{\frac{n-1}{n} W + \frac{1}{n} B}{W}} , $$ {#eq:mcm-rhat}
trong đó $\bar\theta$ là trung bình của $m$ trung bình chuỗi. $W$ là phương sai bên trong các chuỗi, còn $B/n$ là phương sai của các trung bình. Nếu mọi chuỗi cùng lấy mẫu một hậu nghiệm, $B/n$ vào khoảng $W/n$, và tử số gần bằng $W$. Khi đó $\hat R$ gần bằng 1. Nếu các chuỗi nằm ở những chỗ khác nhau, $B$ lớn và $\hat R$ lớn. Bình phương của $\hat R$ ước lượng phương sai sẽ giảm bao nhiêu nếu các chuỗi chạy mãi, nên $\hat R$ được gọi là **hệ số giảm thang đo tiềm năng**:

```go file=examples/F6/mcmc/hmc.go region=rhat
// RHat returns the potential scale reduction of Gelman and Rubin for coordinate i of m chains of n
// points each: W is the mean of the variances within the chains, B/n the variance of their means, and
// R = sqrt(((n-1)/n W + B/n)/W). It is near 1 when the chains agree.
func RHat(chains [][][]float64, i int) float64 {
    m, n := len(chains), len(chains[0])
    means, w := make([]float64, m), 0.0
    for c, ch := range chains {
        for _, p := range ch {
            means[c] += p[i]
        }
        means[c] /= float64(n)
        s := 0.0
        for _, p := range ch {
            s += (p[i] - means[c]) * (p[i] - means[c])
        }
        w += s / float64(n-1) / float64(m)
    }
    mm := 0.0
    for _, v := range means {
        mm += v / float64(m)
    }
    b := 0.0
    for _, v := range means {
        b += (v - mm) * (v - mm) * float64(n) / float64(m-1)
    }
    v := float64(n-1)/float64(n)*w + b/float64(n)
    return math.Sqrt(v / w)
}
```

Với bốn chuỗi của hình sin tắt dần, $\hat R = 24.1$ cho $A$ và $33.1$ cho $f$. Một quy tắc cũ cho chạy tiếp tới khi $\hat R$ xuống dưới 1,1. Năm 2021, Vehtari và các đồng nghiệp đòi 1,01, từ một phiên bản tinh chỉnh của thống kê này [@vehtari2021]. Bốn chuỗi trượt rất xa, và chúng trượt ngay lập tức: thống kê không cần biết giá trị thật nằm ở đâu.

## Bao lâu thì đủ?

Bốn chuỗi thực sự hội tụ cho thấy $\hat R$ tiến tới 1 như thế nào. Phép kiểm thử `TestRHatLength` cho chúng xuất phát gần đỉnh thật, ở $f = 1.9$; 1,95; 2,05 và 2,1 Hz, với $A$ từ 0,8 đến 1,25. Nó tính $\hat R$ trên $n$ bước đầu của mỗi chuỗi theo hai cách. Cách thứ nhất bỏ nửa đầu của mỗi chuỗi, coi đó là giai đoạn khởi động. Cách thứ hai giữ mọi bước và cắt mỗi chuỗi làm hai nửa, để 4 chuỗi thành 8. $\hat R$ tách đôi này nhận ra một chuỗi có nửa đầu khác nửa sau, như một chuỗi còn đang trôi khỏi điểm xuất phát:

| Số bước $n$ | $\hat R$ của $A$, các nửa sau | $\hat R$ của $f$, mọi bước | $\hat R$ tách đôi của $f$, mọi bước |
|---|---|---|---|
| 50 | 1,352 | 1,250 | 1,855 |
| 200 | 1,034 | 1,045 | 1,082 |
| 1000 | 1,006 | 1,012 | 1,022 |
| 5000 | 1,001 | 1,001 | 1,001 |

Sau 50 bước, các chuỗi chưa quên điểm xuất phát, và mọi phiên bản của $\hat R$ đều nói vậy. Phiên bản tách đôi nói to nhất, vì sự trôi của mỗi chuỗi khỏi điểm xuất phát hiện ra thành hiệu giữa hai nửa của nó. Sau 200 bước, các chuỗi qua được ngưỡng cũ 1,1, và sau 5000 bước thì qua ngưỡng chặt 1,01. Các bước đã được chỉnh cho đỉnh, nên các chuỗi này trộn nhanh. Một chuỗi trên một hậu nghiệm khó hơn có thể cần lâu hơn cả trăm lần.

## Điều $\hat R$ không thấy được

$\hat R$ so các chuỗi với nhau, và chỉ với nhau mà thôi. Phép kiểm thử `TestRing` cho bốn chuỗi nữa xuất phát ở $A = 0.13$ và $f = 3.40$; 3,45; 3,50 và 3,55 Hz, tất cả đều ở trong cực tiểu giả. Chúng khớp nhau: $\hat R = 1.0001$ cho $A$ và 1,0035 cho $f$. Cả hai đều qua ngưỡng cũ, và giá trị cho $A$ qua cả ngưỡng chặt. Cả bốn chuỗi đều sai. Bản thân chuỗi xuất phát từ 3,5 Hz có $\hat R$ tách đôi bằng 1,038, cũng qua ngưỡng 1,1.

Một thống kê tính từ các chuỗi không thể biết về một vùng mà không chuỗi nào đã ghé qua. Cách phòng vệ nằm ở các điểm xuất phát và ở những phép so sánh ngoài các chuỗi. Hãy rải các điểm xuất phát khắp tiên nghiệm, rộng hơn hậu nghiệm mà bạn chờ đợi. Hãy so các giá trị $\ln p$ mà các chuỗi đạt tới. Các chuỗi giả nằm thấp hơn các chuỗi thật khoảng 1170, và không hậu nghiệm một đỉnh nào giải thích được điều đó. Hãy dùng những gì bạn biết về bài toán. Ở đây, một phép khớp gần 2 Hz với $\chi^2 = 64$ cho 59 bậc tự do là chấp nhận được, còn một phép khớp với $\chi^2 = 2419$ thì không (@sec:gof-degrees-of-freedom). Và khi hậu nghiệm có thể có nhiều đỉnh, hãy dùng một phương pháp được làm ra để đi qua giữa chúng. Tôi luyện song song (parallel tempering) là một phương pháp như thế: nó chạy thêm các chuỗi trên một hậu nghiệm được làm phẳng.

::: check chk:mcm-convergence
1. Bốn chuỗi có các trung bình 2,00; 2,01; 1,99 và 2,00, mỗi chuỗi có phương sai 0,0004, từ 1000 điểm mỗi chuỗi. Hãy tính $W$, $B$ và $\hat R$.
2. Vì sao $\hat R$ tách đôi bắt được một chuỗi vẫn đang trôi, trong khi $\hat R$ thường của các nửa sau có thể không bắt được?
3. Bốn chuỗi xuất phát gần nhau cho $\hat R = 1.002$. Bạn có thể kết luận gì, và không thể kết luận gì?
:::
