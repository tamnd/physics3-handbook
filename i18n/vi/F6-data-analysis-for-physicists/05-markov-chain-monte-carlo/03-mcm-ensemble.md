---
title: Các bộ lấy mẫu tập hợp
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/03-mcm-ensemble.md
source_hash: "dea1fb42"
translator: agent:m1ch08
reviewed_by: ""
---

Một bước Metropolis có độ dài và hướng, và cả hai phải hợp với hậu nghiệm. Khi hậu nghiệm là một thung lũng dài, hẹp nằm dọc một đường chéo, không bước nào dọc theo các trục hợp với nó. Mục này dựng một thung lũng như thế từ các siêu tân tinh, và đi qua nó bằng một bộ lấy mẫu không cần cỡ bước.

## Một thung lũng trong các siêu tân tinh

Chương 4 cố định độ giật ở $j_0 = 1$, giá trị của mô hình chuẩn của vũ trụ học. Độ giật là số hạng tiếp theo, sau độ giảm tốc, trong khai triển của khoảng cách theo dịch chuyển đỏ (@sec:bay-grid). Hãy thả nó tự do. `MuJ` tính môđun với khoảng cách độ sáng khai triển tới $z^3$, và `Jerk` là hậu nghiệm của $\Delta$, $q_0$ và $j_0$ với các tiên nghiệm phẳng:

```go file=examples/F6/mcmc/mcmc.go region=valley
// MuJ returns the distance modulus at z for H0 = 70 km/s/Mpc, with the deceleration q0 and
// the jerk j0, from the expansion of the luminosity distance to z^3.
func MuJ(z, q0, j0 float64) float64 {
    dl := posterior.C * z / 70 * (1 + (1-q0)*z/2 - (1-q0-3*q0*q0+j0)*z*z/6)
    return 5*math.Log10(dl) + 25
}

// Jerk is the posterior of the offset delta, the deceleration q0 and the jerk j0, with flat
// priors: x = (delta, q0, j0). Below z = 0.5 the data fix q0 and j0 badly apart, and the
// posterior is a long and thin valley along a line in the plane of q0 and j0.
func Jerk(sn []posterior.SN) LogPost {
    return func(x []float64) float64 {
        s := 0.0
        for _, p := range sn {
            r := (p.Mu - MuJ(p.Z, x[1], x[2]) - x[0]) / p.U
            s += r * r
        }
        return -s / 2
    }
}
```

Dưới $z = 0.5$, số hạng chứa $z^3$ nhỏ, và hệ số của nó chứa cả $q_0$ lẫn $j_0$. Một $j_0$ lớn hơn có thể được bù bằng một $q_0$ nhỏ hơn, nên dữ liệu xác định một tổ hợp của hai đại lượng tốt hơn nhiều so với từng đại lượng. Kết quả là thung lũng trong ô (a) của @fig:mcm-valley. Hệ số tương quan của $q_0$ và $j_0$ là $-0.960$. Tính theo đơn vị của hai độ lệch chuẩn, thung lũng dài gấp $\sqrt{1.96/0.04} = 7$ lần bề rộng của nó.

Chạy thuật toán Metropolis trên đó với các bước dọc theo trục. Một bước đủ dài để đi dọc thung lũng thì phần lớn rơi ra ngoài và bị từ chối. Một bước đủ ngắn để ở bên trong thì chỉ bò. Phép kiểm thử `TestJerk` thử năm cỡ bước, mỗi cỡ là một bội của $2.38/\sqrt{3}$ lần độ lệch chuẩn của mỗi tham số. Mỗi chuỗi đi 64 000 bước từ trung bình của hậu nghiệm:

| Bội của bước | Được chấp nhận | Bước nhảy bình phương trung bình của $j_0$ |
|---|---|---|
| 0,05 | 79,2 phần trăm | 0,0021 |
| 0,1 | 61,5 phần trăm | 0,0058 |
| 0,2 | 39,0 phần trăm | 0,0127 |
| 0,4 | 19,0 phần trăm | 0,0199 |
| 1 | 4,8 phần trăm | 0,0205 |

Bước nhảy thôi tăng ở gần 0,02. Bước đầy đủ của @sec:mcm-tuning, vốn hợp với một phân bố đích tròn, ở đây chấp nhận chưa tới một bước trong hai mươi bước. Hậu nghiệm có độ lệch chuẩn 0,78 theo $j_0$, tức phương sai 0,61. Ngay cả chuỗi tốt nhất trong số này cũng cần khoảng 30 bước để đi được một bề rộng của chính nó, tính theo bình phương trung bình.

## Bước kéo giãn

Năm 2010, Goodman và Weare đề xuất dịch chuyển nhiều người đi cùng một lúc, và để chính những người đi quyết định các bước [@goodman2010]. Lấy một tập hợp $K$ người đi, mỗi người đi là một điểm trong không gian $d$ tham số. Để dịch chuyển người đi $x_k$, chọn ngẫu nhiên một người đi khác $x_j$ và đề xuất một điểm trên đường thẳng qua cả hai:
$$ y = x_j + z\,(x_k - x_j) . $$ {#eq:mcm-stretch}
Thừa số $z$ là ngẫu nhiên, với mật độ
$$ g(z) \propto \frac{1}{\sqrt{z}} \quad \text{với } \frac{1}{a} \le z \le a , $$ {#eq:mcm-g}
và bằng không ở ngoài khoảng ấy. Hằng số $a$ thường bằng 2. Khi $z > 1$, người đi rời xa $x_j$, còn khi $z < 1$, nó tiến lại gần. Bước được chấp nhận với xác suất
$$ \alpha = \min\!\left(1, z^{d-1} \frac{p(y)}{p(x_k)}\right) . $$ {#eq:mcm-stretch-accept}

::: figure fig:mcm-stretch {fig=f6-05-stretch width=1}
Bước kéo giãn của Goodman và Weare. (a) Một tập hợp người đi (các chấm) trong một thung lũng dài, nằm nghiêng. Để dịch chuyển người đi $x_k$, chọn một người đi khác $x_j$ và đề xuất một điểm trên đường thẳng qua cả hai, $y = x_j + z\,(x_k - x_j)$. Với $a = 2$, thừa số $z$ nằm giữa $\tfrac12$ và 2, tức phần đậm của đường thẳng. (b) Mật độ $g(z) \propto 1/\sqrt{z}$ trên $[1/a, a]$, ở đây với $a = 2$. Nó có tính chất $g(1/z) = z\, g(z)$.
:::

Thừa số $z^{d-1}$ là hệ số Hastings của bước này. Một bước với thừa số $z$ kéo giãn thể tích quanh $x_k$ theo $z^d$. Dọc theo đường thẳng, vốn là một trong $d$ hướng, bản thân $g$ đã đảm nhận một lũy thừa của $z$, nhờ $g(1/z) = z\,g(z)$. Còn lại $d - 1$ lũy thừa, và @eq:mcm-stretch-accept đưa chúng trở lại (@exr:mcm-zfactor).

Rút $z$ bằng hàm ngược của hàm phân bố của nó. Tích phân của $g$ tỉ lệ với $\sqrt{z}$, nên $\sqrt{z}$ phân bố đều giữa $1/\sqrt{a}$ và $\sqrt{a}$. Với $u = 1 + (a - 1)U$, trong đó $U$ phân bố đều, ta có $z = u^2/a$. Hàm `Stretch` thực hiện hết lượt này đến lượt khác, và trong mỗi lượt nó dịch chuyển mỗi người đi một lần:

```go file=examples/F6/mcmc/mcmc.go region=stretch
// Stretch moves an ensemble of walkers by the stretch move of Goodman and Weare. Each walker k
// in turn picks another walker j at random and proposes y = x_j + z (x_k - x_j), where z has the
// density proportional to 1/sqrt(z) on [1/a, a]. In d dimensions the move is accepted with the
// probability min(1, z^(d-1) p(y)/p(x_k)). It returns the walkers after each sweep and the moves
// accepted.
func Stretch(logPost LogPost, walkers [][]float64, sweeps int, a float64,
    rng *rand.Rand) ([][][]float64, int) {
    nw, d := len(walkers), len(walkers[0])
    x, lp := make([][]float64, nw), make([]float64, nw)
    for k := range x {
        x[k] = append([]float64(nil), walkers[k]...)
        lp[k] = logPost(x[k])
    }
    out, acc := make([][][]float64, sweeps), 0
    for s := range out {
        for k := range x {
            j := rng.IntN(nw - 1) // any walker but k
            if j >= k {
                j++
            }
            u := 1 + (a-1)*rng.Float64()
            z := u * u / a // z from g(z), by the inverse of its distribution
            y := make([]float64, d)
            for i := range y {
                y[i] = x[j][i] + z*(x[k][i]-x[j][i])
            }
            ly := logPost(y)
            if math.Log(rng.Float64()) < float64(d-1)*math.Log(z)+ly-lp[k] {
                x[k], lp[k] = y, ly
                acc++
            }
        }
        out[s] = append([][]float64(nil), x...)
    }
    return out, acc
}
```

Một bộ lấy mẫu dịch chuyển cả một tập hợp bằng những bước như thế là một **bộ lấy mẫu tập hợp**, và nó không có cỡ bước nào để chỉnh. Những người đi tản ra khắp hậu nghiệm, và đường thẳng qua hai người đi theo đúng hình dạng của tập hợp. Trong một thung lũng, các đường thẳng phần lớn nằm dọc theo thung lũng, nên các bước dài theo chiều dọc và ngắn theo chiều ngang. Goodman và Weare gọi tính chất này là *tính bất biến afin*. Kéo giãn hay làm nghiêng các tọa độ bằng một ánh xạ tuyến tính bất kì, và bước di chuyển vẫn làm đúng việc ấy trong các tọa độ mới. Đối với tập hợp, thung lũng của $q_0$ và $j_0$ trông như một hậu nghiệm tròn.

## Đi qua thung lũng

Phép kiểm thử `TestJerk` cho 32 người đi xuất phát trong một đám nhỏ gần $(\Delta, q_0, j_0) = (0.03, -0.45, 1)$, các giá trị của Chương 4. Nó chạy 2000 lượt, tức 64 000 lần tính hậu nghiệm, bằng số lần của mỗi chuỗi Metropolis ở trên. Hai trăm năm mươi lượt đầu là giai đoạn khởi động. Những người đi chấp nhận 63,8 phần trăm số bước, và hậu nghiệm là:

| Tham số | Trung bình | Độ lệch chuẩn |
|---|---|---|
| $\Delta$ | 0,0507 | 0,0114 |
| $q_0$ | $-0.149$ | 0,129 |
| $j_0$ | $-1.08$ | 0,78 |

Độ dời đã chuyển từ 0,0317 sang 0,0507, vì nó tương quan với $q_0$, và giờ đây $q_0$ được tự do đi dọc thung lũng. Khai triển tới $z^3$ còn thô ở $z = 0.5$, nên các con số này mô tả mô hình của khai triển chứ không phải vũ trụ. Bài thực hành của @sec:mcm-supernova-lab khớp mô hình đầy đủ của vũ trụ học chuẩn thay vào đó.

::: figure fig:mcm-valley {fig=f6-05-valley width=1}
Một thung lũng dài: tập hợp đối đầu thuật toán Metropolis. Hậu nghiệm của $\Delta$, $q_0$ và $j_0$ từ 955 siêu tân tinh có dịch chuyển đỏ dưới $z = 0.5$, với các tiên nghiệm phẳng, trong đó $q_0$ và $j_0$ có hệ số tương quan $-0.960$. (a) Các chấm xám là 5600 điểm của tập hợp 32 người đi, trên mặt phẳng của $q_0$ và $j_0$. Đường màu nhấn là 2000 bước đầu tiên của một chuỗi Metropolis xuất phát từ trung bình, với các bước dọc theo trục bằng 0,4 lần $2.38/\sqrt{3}$ lần mỗi độ lệch chuẩn. (b) Bước nhảy bình phương trung bình của $j_0$ cho mỗi lần tính hậu nghiệm. Các chấm là các chuỗi Metropolis với năm cỡ bước, ghi kèm tỉ lệ chấp nhận bên cạnh mỗi chấm. Đường nét đứt là tập hợp, 0,0675.
:::

Tốc độ là bước nhảy bình phương trung bình cho mỗi lần tính hậu nghiệm. Một lượt tốn 32 lần tính và dịch chuyển mỗi người đi trong 32 người đi một lần. Khi đó bước nhảy của một người đi từ lượt này sang lượt sau chính là bước nhảy cho mỗi lần tính của cả tập hợp. Với $j_0$, nó bằng 0,0675, so với 0,0205 của chuỗi Metropolis tốt nhất: lớn gấp 3,3 lần. Một người đi cần khoảng $0.78^2/0.0675 = 9$ lượt, tức 288 lần tính, để đi được một bề rộng của $j_0$. Trong 288 lần tính ấy, cả 32 người đi đều đi xa được như thế, nên cái giá là 9 lần tính cho mỗi người đi. Ô (a) của @fig:mcm-valley cho thấy vì sao. Trong 2000 bước, chuỗi Metropolis đi zích zắc dọc theo một phần của thung lũng.

Tập hợp vượt qua những phép kiểm thử giống như chuỗi Metropolis. Trên phân bố đích Gauss của @fig:mcm-chain, với hệ số tương quan 0,9, `TestStretch` chạy 4000 lượt của 32 người đi và bỏ đi 400 lượt đầu. Nó tìm được các trung bình 0, các độ lệch chuẩn 1 và hệ số tương quan 0,9, trong phạm vi dung sai của phép kiểm thử, lần lượt là 0,06, 0,05 và 0,01. Mô phỏng `mcmc` thêm các sai số Monte Carlo, từ 50 khối của chuỗi. Tập hợp cho hệ số tương quan $0.914 \pm 0.016$, còn một chuỗi Metropolis 200 000 bước cho $0.901 \pm 0.009$. Trên hậu nghiệm của Chương 4, tập hợp tìm ra các trung bình và hệ số tương quan của lưới. Nó khớp trong phạm vi 0,0005 theo $\Delta$, 0,002 theo $q_0$ và 0,01 theo hệ số tương quan.

## Khi nào tập hợp thất bại

Bước kéo giãn có những giới hạn của nó. Các đề xuất của nó nằm trên những đường thẳng qua từng cặp người đi, nên những người đi phải trải ra khắp không gian. Nếu tất cả xuất phát trên một đường thẳng, hay trên một mặt phẳng trong không gian ba chiều, họ sẽ ở mãi trên đó. Hãy cho họ xuất phát trong một đám nhỏ có độ trải theo mọi hướng, và dùng số người đi nhiều hơn hai lần số tham số. Ba mươi hai người đi của `TestJerk` phủ 3 tham số mà vẫn dư dả.

Những người đi cũng phụ thuộc vào nhau. Giả sử một nửa số người đi nằm ở mỗi đỉnh của một hậu nghiệm có hai đỉnh. Các đường thẳng nối hai đỉnh băng qua một vùng hậu nghiệm thấp, và những bước dọc theo chúng bị từ chối. Khi đó tập hợp lấy mẫu được từng đỉnh, nhưng với trọng số sai. Khi có nhiều chiều, một đường thẳng qua hai người đi hiếm khi chỉ về nơi hậu nghiệm lớn, và tỉ lệ chấp nhận giảm. Bước kéo giãn hợp với những hậu nghiệm có từ vài đến vài chục tham số và một đỉnh, và điều đó bao gồm nhiều phép khớp trong vật lí. Tính bất biến afin gỡ được một phép kéo giãn hay một độ nghiêng nhưng không gỡ được một chỗ uốn cong, nên một thung lũng cong, hình quả chuối, vẫn làm tập hợp chậm lại.

Foreman-Mackey và các đồng nghiệp đã viết gói Python `emcee` quanh bước kéo giãn [@foremanmackey2013]. Gói này biến phương pháp thành một công cụ tiêu chuẩn của thiên văn học, và nhiều phép khớp siêu tân tinh cũng như hành tinh ngoài hệ Mặt Trời chạy trên nó. Ba mươi dòng của `Stretch` chứa cùng thuật toán ấy.

::: check chk:mcm-ensemble
1. Người đi $x_k = (1, 1)$ được dịch chuyển nhờ $x_j = (0, 0)$ và thừa số $z = 2$. Điểm nào được đề xuất, và $z$ có thể nhận những giá trị nào khi $a = 2$?
2. Trong ba chiều, một bước kéo giãn với $z = 2$ đề xuất một điểm có hậu nghiệm bằng 0,3 lần. Nó được chấp nhận với xác suất bao nhiêu?
3. Vì sao những người đi không được cùng xuất phát trên một đường thẳng?
:::
