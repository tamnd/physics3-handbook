---
title: Monte Carlo Hamilton
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/04-mcm-hamiltonian.md
source_hash: "e6a73287"
translator: agent:m1ch08
reviewed_by: ""
---

Một bước đi ngẫu nhiên phải trả giá cho mỗi chiều. Ở @sec:mcm-tuning, bước Metropolis tốt nhất trên một phân bố đích Gauss co lại như $2.38/\sqrt{d}$, nên chuỗi cần khoảng $d$ bước để đi ngang qua hậu nghiệm một lần. Tập hợp cũng không khá hơn khi có nhiều chiều. Mục này dùng thêm một thông tin nữa, đó là gradient của hậu nghiệm. Có nó, chuỗi chuyển động như một hạt lăn trên hậu nghiệm, và mỗi lần di chuyển có thể đi ngang qua toàn bộ hậu nghiệm.

## Một hạt trên hậu nghiệm

Hãy gán cho mỗi tham số $\theta_i$ một động lượng $\phi_i$, và định nghĩa một năng lượng:
$$ H(\theta, \phi) = U(\theta) + \tfrac12 \sum_i \phi_i^2 , \qquad U(\theta) = -\ln p(\theta) . $$ {#eq:mcm-energy}
Thế năng $U$ thấp ở nơi hậu nghiệm cao. Mật độ $e^{-H}$ là tích $p(\theta)\, e^{-|\phi|^2/2}$. Theo mật độ ấy, $\theta$ tuân theo hậu nghiệm, còn mỗi $\phi_i$ là một biến chuẩn tắc độc lập. Một mẫu của $(\theta, \phi)$ lấy từ $e^{-H}$ cho ta một mẫu của hậu nghiệm khi bỏ các động lượng đi.

Giờ hãy cho điểm ấy chuyển động theo các phương trình Hamilton, $\dot\theta_i = \phi_i$ và $\dot\phi_i = \partial \ln p / \partial \theta_i$. Chuyển động giữ nguyên $H$, nên nó chạy dọc một đường mức của $e^{-H}$. Nó cũng giữ nguyên thể tích của không gian pha, theo định lí Liouville (@sec:ham-phase-space). Vì vậy một mật độ chỉ phụ thuộc vào $H$ không đổi dưới chuyển động. Hạt đổi thế năng lấy động năng. Nó có thể đi rất xa điểm xuất phát mà vẫn đáp xuống nơi $e^{-H}$ lớn như trước.

**Monte Carlo Hamilton** dựng một chuỗi từ chuyển động này [@duane1987; @neal2011]. Mỗi bước làm ba việc:

1. Rút một động lượng mới, mỗi $\phi_i$ từ $N(0, 1)$.
2. Theo chuyển động qua $L$ bước nhảy cóc có độ dài $\epsilon$, từ $(\theta, \phi)$ tới $(\theta', \phi')$.
3. Chấp nhận $\theta'$ với xác suất
$$ \alpha = \min\!\left(1, e^{-\Delta H}\right) , \qquad \Delta H = H(\theta', \phi') - H(\theta, \phi) . $$ {#eq:mcm-hmc-accept}

Bước nhảy cóc là bước của Chương 7 của F5 (@eq:ham-leapfrog), với gradient của $\ln p$ đóng vai lực. Bước $\epsilon$ của nó chính là $h$ của F5:
$$ \phi \leftarrow \phi + \tfrac{\epsilon}{2} \nabla \ln p(\theta) , \qquad \theta \leftarrow \theta + \epsilon\, \phi , \qquad \phi \leftarrow \phi + \tfrac{\epsilon}{2} \nabla \ln p(\theta) . $$ {#eq:mcm-leapfrog}

Chuyển động chính xác sẽ cho $\Delta H = 0$, và mọi bước đều được chấp nhận. Bước nhảy cóc có một sai số nhỏ về năng lượng, và bước chấp nhận bù lại sai số ấy. Sự bù này là chính xác, vì bước nhảy cóc giữ được hai tính chất của chuyển động thật. Nó giữ thể tích của không gian pha, vì mỗi phần trong ba phần của nó là một phép trượt. Nó cũng thuận nghịch: từ $(\theta', -\phi')$, cùng $L$ bước ấy dẫn trở về $(\theta, -\phi)$ (@sec:ham-reversal). Một đề xuất có cả hai tính chất là một đề xuất đối xứng trên các cặp $(\theta, \phi)$. Khi đó tỉ số của @sec:mcm-metropolis-hastings là tỉ số của các mật độ, $e^{-H(\theta', \phi')}/e^{-H(\theta, \phi)} = e^{-\Delta H}$. Một lần chạy động lực học phân tử giữ lại sai số của bước thời gian, còn Monte Carlo Hamilton xoá sai số ấy với cái giá là vài lần từ chối.

Hàm `HMC` làm theo ba bước trên. Nó đo tọa độ $i$ theo đơn vị `scale[i]`, một ước lượng độ lệch chuẩn của tọa độ ấy, để một cỡ bước hợp với mọi tọa độ:

```go file=examples/F6/mcmc/hmc.go region=hmc
// HMC runs n steps of Hamiltonian Monte Carlo on logPost, whose gradient is grad. The coordinate i is
// measured in units of scale[i]. Each step draws a momentum from N(0, 1) for each coordinate and follows
// the motion with the energy H = -ln p(x) + |p|^2/2 by l leapfrog steps of the length eps. It accepts the
// end of the trajectory with the probability min(1, exp(-dH)), where dH is the error of the energy. It
// returns the chain, the number of trajectories accepted and the error dH of each.
func HMC(logPost LogPost, grad Grad, x0, scale []float64, eps float64, l, n int,
    rng *rand.Rand) ([][]float64, int, []float64) {
    d := len(x0)
    x := append([]float64(nil), x0...)
    lp, g := logPost(x), grad(x)
    chain, dH, acc := make([][]float64, n), make([]float64, n), 0
    for t := range chain {
        p := make([]float64, d)
        h0 := -lp
        for i := range p {
            p[i] = rng.NormFloat64()
            h0 += p[i] * p[i] / 2
        }
        y, gy := append([]float64(nil), x...), g
        for s := 0; s < l; s++ { // the leapfrog: a half kick, a drift, a half kick
            for i := range p {
                p[i] += eps / 2 * scale[i] * gy[i]
                y[i] += eps * scale[i] * p[i]
            }
            gy = grad(y)
            for i := range p {
                p[i] += eps / 2 * scale[i] * gy[i]
            }
        }
        ly := logPost(y)
        h1 := -ly
        for i := range p {
            h1 += p[i] * p[i] / 2
        }
        dH[t] = h1 - h0
        if math.Log(rng.Float64()) < -dH[t] { // a trajectory with dH <= 0 is always accepted
            x, lp, g = y, ly, gy
            acc++
        }
        chain[t] = x
    }
    return chain, acc, dH
}
```

Mỗi bước nhảy cóc cần một gradient, nên một quỹ đạo $L$ bước tốn $L$ gradient và cho một điểm của chuỗi. Với các hậu nghiệm của chương này, một gradient tốn gần bằng một lần tính hậu nghiệm. Khi đó cái giá của một bộ lấy mẫu là số lần tính hay số gradient của nó. Với một mô hình lớn, chương trình lấy đạo hàm tự động mã của hậu nghiệm, với giá gấp vài lần một lần tính.

## Cỡ bước và vách đá

Lấy phân bố đích Gauss của @fig:mcm-chain, với các độ lệch chuẩn 1 và hệ số tương quan 0,9. Dọc trục hẹp, độ lệch chuẩn là $\sigma_\text{min} = \sqrt{1 - 0.9} = 0.316$. Dọc trục ấy, $U$ là năng lượng của một dao động tử có tần số góc $\omega = 1/\sigma_\text{min}$. F5 đã thấy bước nhảy cóc ổn định khi $h < 2/\omega$, ở đây nghĩa là
$$ \epsilon < 2\,\sigma_\text{min} = 0.632 . $$ {#eq:mcm-hmc-limit}

Phép kiểm thử `TestHMCEdge` chạy 20 000 quỹ đạo cho mỗi bước $\epsilon$, với $L$ chọn sao cho $L\epsilon$ gần bằng 3:

| $\epsilon$ | $L$ | Được chấp nhận | Trung bình của $\lvert \Delta H \rvert$ |
|---|---|---|---|
| 0,1 | 30 | 99,9 phần trăm | 0,0019 |
| 0,4 | 8 | 84,1 phần trăm | 0,354 |
| 0,55 | 5 | 61,1 phần trăm | 1,25 |
| 0,62 | 5 | 26,8 phần trăm | 10,1 |
| 0,65 | 5 | 5,4 phần trăm | 270 |
| 0,7 | 4 | 2,6 phần trăm | 1317 |

Dưới giới hạn, sai số vẫn bị chặn, trong dải của @eq:ham-band. Dải ấy rộng ra khi $\omega\epsilon$ tiến tới 2, và sai số tăng nhanh gần 0,6. Vượt giới hạn, chuyển động dọc trục hẹp lớn dần sau mỗi bước, và sai số năng lượng lên tới hàng trăm. Chuỗi dừng lại, ở vách đá mà ô (b) của @fig:mcm-hamilton vẽ ra. Có một điểm phá vỡ quy luật: ở $\epsilon = 0.6$ với $L = 5$, 93 phần trăm số quỹ đạo được chấp nhận. Mỗi bước quay pha của dao động hẹp một góc $\arccos(1 - \omega^2\epsilon^2/2) = 2.498$, nên năm bước quay nó 12,49, gần bằng $4\pi$. Quỹ đạo kết thúc gần pha mà nó đã xuất phát, và sai số năng lượng gần như triệt tiêu. Với $L = 4$ hay 6 ở cùng cỡ bước, các góc quay là 9,99 và 14,99, xa mọi bội của $2\pi$, và chỉ 58 và 52 phần trăm số quỹ đạo được chấp nhận. Con số 93 phần trăm là may mắn của các con số, trên một phân bố đích chỉ có một tần số hẹp. Nó không phải là lí do để chọn một bước sát giới hạn.

::: figure fig:mcm-hamilton {fig=f6-05-hamilton width=1}
Monte Carlo Hamilton trên một phân bố đích Gauss với các độ lệch chuẩn 1 và hệ số tương quan 0,9. (a) Bốn quỹ đạo gồm 15 bước nhảy cóc dài 0,2, quỹ đạo sau bắt đầu ở cuối quỹ đạo trước, từ $(-1.5, -1.2)$. Các đường cong là các đường mức ở 1, 2 và 3 độ lệch chuẩn. Mỗi quỹ đạo đi ngang qua một phần lớn của phân bố đích. (b) Tỉ lệ số quỹ đạo được chấp nhận (các chấm) và trung bình của $\lvert \Delta H \rvert$ (các vòng tròn rỗng, trên trục lôgarit bên phải). Cả hai được vẽ theo bước $\epsilon$, với $L\epsilon$ gần bằng 3. Đường nét đứt là giới hạn ổn định, $\epsilon = 0.632$. Chấm cao ở $\epsilon = 0.6$ đến từ năm bước quay dao động hẹp gần đúng $4\pi$.
:::

Với $\epsilon = 0.3$ và $L = 10$, `TestHMC` chấp nhận 96,5 phần trăm số quỹ đạo. Nó tìm được độ lệch chuẩn 1 của $x_0$ và hệ số tương quan 0,9, sai lệch không quá 0,01 và 0,005. Ô (a) của @fig:mcm-hamilton cho thấy vì sao chuỗi đi nhanh: một quỹ đạo chạy dọc chiều dài của phân bố đích và quay lại ở hai đầu. Bước nhảy bình phương trung bình của $x_0$ là 0,282 cho mỗi gradient, so với 0,174 cho mỗi lần tính của một chuỗi Metropolis với bước của @sec:mcm-tuning. Trong hai chiều, đó là một lợi thế khiêm tốn, nhưng nó lớn dần theo $d$.

## Nhiều chiều

Phép kiểm thử `TestDims` cho mỗi bộ lấy mẫu 200 000 lần tính hay gradient trên một phân bố đích chuẩn tắc trong 10 và trong 100 chiều. Chuỗi Metropolis lấy bước $2.38/\sqrt{d}$, tập hợp có $\max(2d, 32)$ người đi, còn chuỗi Hamilton lấy $L = 10$ bước dài $\epsilon = 0.3$. Bảng cho bước nhảy bình phương trung bình của $x_0$ cho mỗi lần tính hay mỗi gradient:

| Bộ lấy mẫu | $d = 10$ | $d = 100$ |
|---|---|---|
| Metropolis | 0,122 | 0,0133 |
| Tập hợp | 0,058 | 0,0025 |
| Hamilton, $L = 10$ | 0,329 | 0,379 |
| Hamilton, $L = 20$ | 0,0031 | 0,0032 |

Từ 10 lên 100 chiều, bước nhảy của chuỗi Metropolis chỉ còn 1/9, gần với hệ số 10 của $d$, còn bước nhảy của tập hợp chỉ còn 1/23. Chuỗi Hamilton không chậm đi chút nào, và nó vẫn chấp nhận 98,8 phần trăm số quỹ đạo. Neal cho xu hướng khi $d$ lớn [@neal2011]: bước phải co lại như $d^{-1/4}$ để giữ tỉ lệ chấp nhận không đổi. Khi đó số gradient cho mỗi điểm độc lập tăng như $d^{1/4}$, còn số lần tính của Metropolis tăng như $d$. Bản thân mỗi lần tính tốn khoảng $d$ phép tính, và từ đó ra các thời gian tính của Neal, $d^{5/4}$ và $d^2$. Trong 100 chiều, bước nhảy bình phương trung bình của chuỗi Hamilton cho mỗi gradient lớn gấp 28,5 lần của chuỗi Metropolis cho mỗi lần tính.

Hàng cuối là một lời cảnh báo. Với $L = 20$, quỹ đạo kéo dài $L\epsilon = 6$, mà chuyển động trên một phân bố đích chuẩn tắc có chu kì $2\pi = 6.28$. Hạt quay về gần đúng chỗ xuất phát, và bước nhảy chỉ còn khoảng 1/100. Trên một hậu nghiệm thật, các chu kì khác nhau theo từng hướng, và một độ dài cố định có thể trùng với một trong số đó. Một cách chữa là rút $\epsilon$ hay $L$ ngẫu nhiên cho mỗi quỹ đạo. Cách khác, mà các chương trình như Stan dùng, là dừng mỗi quỹ đạo khi nó bắt đầu quay lại.

## Lại là thung lũng

Thung lũng của $q_0$ và $j_0$ ở @sec:mcm-ensemble là một phép thử khó trong ba chiều. `JerkGrad` cho gradient của hậu nghiệm ấy từ các đạo hàm của `MuJ`, và `TestJerkGrad` so nó với các sai phân trung tâm tới $10^{-4}$. Phép kiểm thử `TestHMCValley` đặt thang đo của mỗi tọa độ bằng độ lệch chuẩn của nó và chạy các quỹ đạo 20 bước dài 0,15. Nó tiêu 64 000 gradient, bằng số lần tính của mỗi chuỗi ở @sec:mcm-ensemble:

| Bộ lấy mẫu | Được chấp nhận | Bước nhảy của $j_0$ cho mỗi lần tính hay gradient |
|---|---|---|
| Chuỗi Metropolis tốt nhất | 4,8 phần trăm | 0,0205 |
| Tập hợp 32 người đi | 63,8 phần trăm | 0,0675 |
| Hamilton, $\epsilon = 0.15$, $L = 20$ | 86,4 phần trăm | 0,0597 |

Các thang đo nằm dọc theo các trục và không biết gì về hệ số tương quan $-0.960$. Dù vậy các quỹ đạo vẫn tìm ra thung lũng, vì lực chỉ vào trong thung lũng từ cả hai phía. Trong ba chiều, tập hợp và chuỗi Hamilton ngang nhau, và tập hợp không cần gradient. Nhưng khi $d$ tăng, chuỗi Hamilton vượt lên.

## Khi nào nó thất bại

Monte Carlo Hamilton cần một gradient. Một hậu nghiệm có bước nhảy, hay có một tham số chỉ nhận giá trị nguyên, thì không có gradient. Phương pháp cũng cần một cỡ bước cho toàn bộ hậu nghiệm. Giả sử độ cong thay đổi nhiều lần từ vùng này sang vùng khác. Khi đó một bước hợp với vùng rộng sẽ vượt giới hạn của @eq:mcm-hmc-limit ở vùng hẹp. Sai số năng lượng bùng nổ, và các chương trình như Stan báo quỹ đạo ấy là một lần phân kì. Cuối cùng, nó chỉ vượt được một sống núi giữa hai đỉnh nếu sống núi ấy thấp. Hạt không thể leo cao hơn điểm xuất phát quá động năng mà nó được cho, trung bình khoảng $d/2$. Một sống núi cao nhiều đơn vị của $U$ chặn nó lại, như chặn một chuỗi Metropolis.

::: check chk:mcm-hamiltonian
1. Một hậu nghiệm có dạng Gauss với các độ lệch chuẩn 2 và 0,1 dọc theo các trục của nó, và mọi thang đo bằng 1. Bước $\epsilon$ ổn định lớn nhất là bao nhiêu?
2. Một quỹ đạo kết thúc với $\Delta H = 0.5$. Nó được chấp nhận với xác suất bao nhiêu? Còn với $\Delta H = -0.5$ thì sao?
3. Vì sao phải rút lại động lượng mới ở mỗi bước của chuỗi?
:::
