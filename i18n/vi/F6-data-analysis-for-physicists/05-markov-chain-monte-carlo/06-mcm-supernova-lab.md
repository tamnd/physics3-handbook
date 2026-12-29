---
title: "Thực hành: hằng số Hubble và mật độ vật chất"
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/06-mcm-supernova-lab.md
source_hash: "b9c2797c"
translator: agent:m1ch08
reviewed_by: ""
---

Chương 4 đã khớp các siêu tân tinh của DES-SN5YR bằng một khai triển của khoảng cách theo các lũy thừa của $z$, và chỉ với độ bất định của từng siêu tân tinh. Chương ấy có nói rằng DES cũng công bố một ma trận hiệp phương sai của các sai số hệ thống, cỡ 1829 hàng nhân 1829 cột. Bài thực hành này dùng ma trận hiệp phương sai đó cùng khoảng cách chính xác của một vũ trụ phẳng gồm vật chất và một hằng số vũ trụ học. Nó tìm ba tham số cùng lúc: mật độ vật chất $\Omega_m$, hằng số Hubble $H_0$ và cấp sao tuyệt đối $M$. Một lưới 100 ô cho mỗi trục sẽ cần $10^6$ lần tính hậu nghiệm. Tập hợp của @sec:mcm-ensemble cần ít hơn nhiều.

::: lab lab:mcm-supernovae (Hằng số Hubble và mật độ vật chất từ DES-SN5YR) {kind=data data=des-sn5yr}
*Mục tiêu.* Lấy mẫu hậu nghiệm của $\Omega_m$, $H_0$ và $M$ từ giản đồ Hubble của DES-SN5YR cùng các độ bất định hệ thống của nó. Chứng tỏ rằng các chuỗi đã hội tụ. Đưa ra các trung bình, các độ lệch chuẩn và hệ số tương quan của $\Omega_m$ và $H_0$. So sánh chúng với một phép khớp bỏ qua các sai số hệ thống, với kết quả của DES và với Planck.

*Dụng cụ.* Một máy tính có Go. Gói `examples/F6/mcmc` và ba tệp của bản trích `data/F6/des-sn5yr/extract`: giản đồ `hd.csv`, 20 nút của nó `nodes.csv` và ma trận hiệp phương sai của các nút `nodes-cov.csv`. Tệp `CITATION.md` bên cạnh cho biết nguồn và giấy phép của chúng.

*Các bước.*

1. Đọc các nút và ma trận hiệp phương sai của chúng bằng `ReadNodes`.
2. Viết hậu nghiệm của $(\Omega_m, H_0, M)$ theo @eq:mcm-lcdm và @eq:mcm-lab-post ở dưới. Lấy tiên nghiệm phẳng cho $\Omega_m$ từ 0 đến 1 và cho $H_0$ từ 50 đến 100 km/s/Mpc. Lấy tiên nghiệm Gauss cho $M$ với trung bình $-19.253$ và độ lệch chuẩn 0,027, từ các sao Cepheid của SH0ES [@riess2022].
3. Chạy bốn tập hợp, mỗi tập hợp 32 người đi với bước kéo giãn, mỗi tập hợp từ một điểm xuất phát riêng. Các điểm xuất phát trải từ 0,2 đến 0,5 theo $\Omega_m$ và từ 66 đến 75 theo $H_0$. Cho mỗi tập hợp 2000 lượt và bỏ 500 lượt đầu.
4. Tính $\hat R$ của @eq:mcm-rhat cho mỗi tham số qua bốn tập hợp, và kiểm tra rằng nó nằm dưới 1,01.
5. Đưa ra các trung bình, các độ lệch chuẩn, hệ số tương quan của $\Omega_m$ và $H_0$, và $\chi^2$ của các nút ở giá trị trung bình.
6. Lặp lại với cả 1829 siêu tân tinh và chỉ với độ bất định của từng siêu tân tinh, bằng `ReadHD` và `DiagPost`.
:::

Trong một vũ trụ phẳng gồm vật chất và một hằng số vũ trụ học, tốc độ giãn nở ở dịch chuyển đỏ $z$ là $H_0 E(z)$, và môđun khoảng cách là
$$ \mu(z) = 5 \log_{10} \frac{d_L}{\qty{1}{Mpc}} + 25 , \qquad d_L = (1 + z) \frac{c}{H_0} \int_0^z \frac{\mathrm{d}z'}{E(z')} , \qquad E(z) = \sqrt{\Omega_m (1 + z)^3 + 1 - \Omega_m} . $$ {#eq:mcm-lcdm}
Khi $z$ nhỏ, nó khớp với khai triển của @eq:bay-dl, với $q_0 = \tfrac32 \Omega_m - 1$. Ở $z = 1.12$, nút xa nhất, khai triển không còn dùng được, và phải tính tích phân. `MuFlat` tính nó bằng quy tắc Simpson, với 8 khoảng chia giữa mỗi dịch chuyển đỏ và dịch chuyển đỏ trước nó:

```go file=examples/F6/mcmc/lab.go region=flat
// MuFlat returns the distance moduli at the rising redshifts z in a flat universe of matter and a
// cosmological constant, with the matter density om and H0 = 70 km/s/Mpc: mu = 5 log10(D_L/10 pc), with
// D_L = (1+z) (c/H0) int_0^z dz'/E(z') and E(z) = sqrt(om (1+z)^3 + 1 - om). The integral runs by
// Simpson's rule on 8 slices between each redshift and the one before.
func MuFlat(z []float64, om float64) []float64 {
    e := func(x float64) float64 { return 1 / math.Sqrt(om*(1+x)*(1+x)*(1+x)+1-om) }
    mu := make([]float64, len(z))
    dc, prev := 0.0, 0.0
    for k, zk := range z {
        h := (zk - prev) / 8
        s := e(prev) + e(zk)
        for i := 1; i < 8; i++ {
            s += float64(2+2*(i%2)) * e(prev+float64(i)*h)
        }
        dc += s * h / 3
        prev = zk
        mu[k] = 5*math.Log10((1+zk)*posterior.C/70*dc) + 25
    }
    return mu
}
```

## Ma trận hiệp phương sai và các nút

DES cho các môđun ứng với một cấp sao tuyệt đối, $M_{70} = -19.3232$, giá trị làm cho $H_0 = 70$ (@sec:bay-hubble-lab). Một siêu tân tinh có cấp sao tuyệt đối thật là $M$ thì có môđun $\mu_i + M_{70} - M$. Mô hình cho môđun ứng với $H_0 = 70$, trừ đi $5 \log_{10}(H_0/70)$. Vậy phần dư của siêu tân tinh $i$ là
$$ r_i = \mu_i - \mu(z_i)\big|_{H_0 = 70} - \left[ M - M_{70} - 5 \log_{10} \frac{H_0}{70} \right] , \qquad \ln p = -\frac12 \sum_{i,j} r_i \left(C^{-1}\right)_{ij} r_j - \frac12 \left( \frac{M + 19.253}{0.027} \right)^2 , $$ {#eq:mcm-lab-post}
trong đó $C$ là ma trận hiệp phương sai của các môđun. Các siêu tân tinh chỉ cố định được biểu thức trong ngoặc, một tổ hợp của $M$ và $H_0$. Tiên nghiệm của $M$ khi đó cố định $H_0$.

Với cả 1829 siêu tân tinh, mỗi lần tính tổng sẽ tốn $1829^2 = 3.3 \times 10^6$ phép nhân. Betoule và các đồng nghiệp đã chỉ ra cách nén một giản đồ Hubble cùng ma trận hiệp phương sai của nó [@betoule2014]. Kịch bản tạo ra bản trích khớp 1829 môđun, với đủ ma trận hiệp phương sai, bằng một đường cong tuyến tính theo $\ln z$ giữa 20 nút. Các nút cách đều nhau theo $\ln z$, từ 0,025 đến 1,121. Trước khi khớp, kịch bản dời mỗi môđun một lượng $-5 \log_{10}[(1 + z_\text{hel})/(1 + z)]$, trong đó $z_\text{hel}$ là dịch chuyển đỏ nhìn từ Mặt Trời. Nhờ vậy một dịch chuyển đỏ dùng được cho cả hai thừa số của @eq:mcm-lcdm. Các môđun khớp được ở các nút cùng ma trận hiệp phương sai của chúng mang gần như toàn bộ thông tin của giản đồ cho mọi mô hình trơn. Các độ lệch chuẩn của chúng trải từ 0,012 đến 0,106. Tổng trên các nút chỉ tốn 400 phép nhân. Kịch bản kiểm tra phép nén: $\Lambda$CDM phẳng cho $\Omega_m = 0.3526 \pm 0.0169$ từ ma trận đầy đủ và $0.3528 \pm 0.0169$ từ các nút. `LabPost` là @eq:mcm-lab-post trên các nút:

```go file=examples/F6/mcmc/lab.go region=labpost
// LabPost is the posterior of the matter density, H0 and the absolute magnitude M of a type Ia supernova:
// x = (om, H0, M). The moduli of the data were made with M = M70, which gives H0 = 70; a supernova with the
// true magnitude M has the modulus mu + M70 - M, which must equal MuFlat(z, om) - 5 log10(H0/70). The
// residuals are weighted by the inverse of the covariance. The priors are flat in om between 0 and 1 and
// in H0 between 50 and 100, and Gaussian in M, -19.253 +- 0.027, from the Cepheids of SH0ES.
func LabPost(h HubbleData) (LogPost, error) {
    ci, err := nlfit.Inverse(h.Cov)
    if err != nil {
        return nil, err
    }
    n := len(h.Z)
    r := make([]float64, n)
    return func(x []float64) float64 {
        om, h0, m := x[0], x[1], x[2]
        if om <= 0 || om >= 1 || h0 <= 50 || h0 >= 100 {
            return math.Inf(-1)
        }
        mf := MuFlat(h.Z, om)
        shift := m - posterior.M70 - 5*math.Log10(h0/70)
        for k := range r {
            r[k] = h.Mu[k] - mf[k] - shift
        }
        chi2 := 0.0
        for i := range r {
            s := 0.0
            for j := range r {
                s += ci[i][j] * r[j]
            }
            chi2 += r[i] * s
        }
        pm := (m - posterior.MSH0ES) / posterior.USH0ES
        return -(chi2 + pm*pm) / 2
    }, nil
}
```

## Bạn sẽ thấy gì

Phép kiểm thử `TestLab` chạy các bước trên. Bốn tập hợp tốn $4 \times 32 \times 2000 = 256\,000$ lần tính, và giữ lại 192 000 điểm:

| Đại lượng | Các nút, đủ ma trận hiệp phương sai | 1829 siêu tân tinh, độ bất định riêng |
|---|---|---|
| $\Omega_m$ | $0.3529 \pm 0.0168$ | $0.3635 \pm 0.0114$ |
| $H_0$ (km/s/Mpc) | $71.63 \pm 0.96$ | $71.36 \pm 0.93$ |
| $M$ | $-19.2518$ | |
| Hệ số tương quan của $\Omega_m$ và $H_0$ | $-0.35$ | |
| $\chi^2$ ở giá trị trung bình | 24,86 cho 20 nút | 1688,2 cho 1829 |
| $\hat R$, lớn nhất trong ba | dưới 1,001 | |

Cả ba giá trị của $\hat R$ đều dưới 1,001, từ những điểm xuất phát cách trung bình tới chín độ lệch chuẩn. Các chuỗi đã quên điểm xuất phát, trong chừng mực mà bốn tập hợp có thể cho biết (@sec:mcm-convergence). Các nút cố định hai tổ hợp, $\Omega_m$ và biểu thức trong ngoặc của @eq:mcm-lab-post, nên còn lại 18 bậc tự do. Một $\chi^2$ từ 24,86 trở lên có xác suất 0,13 với 18 bậc tự do, và mô hình khớp tốt.

::: figure fig:mcm-lab {fig=f6-05-lab width=1}
Mật độ vật chất và hằng số Hubble từ DES-SN5YR. (a) Các giá trị của $\Omega_m$ và $H_0$ từ một tập hợp 32 người đi, cứ hai mươi lượt lấy một sau giai đoạn khởi động: 2400 điểm. Ma trận hiệp phương sai của 20 nút chứa các sai số hệ thống. Dấu chữ thập đánh dấu Planck, $\Omega_m = 0.315 \pm 0.007$ và $H_0 = 67.4 \pm 0.5$ km/s/Mpc. (b) Bốn giá trị của $\Omega_m$ với các độ lệch chuẩn của chúng: Planck, 1829 siêu tân tinh với độ bất định riêng, bài thực hành này, và kết quả của DES.
:::

Các sai số hệ thống làm hậu nghiệm của $\Omega_m$ rộng ra 1,47 lần, từ 0,0114 lên 0,0168, và dời tâm của nó từ 0,364 về 0,353. Kết quả của DES cho $\Lambda$CDM phẳng, chỉ từ các siêu tân tinh của họ mà không có dữ liệu nào khác, là $\Omega_m = 0.352 \pm 0.017$ [@des2024]. Bài thực hành khớp với kết quả đó tới 0,001. Planck cho $\Omega_m = 0.315 \pm 0.007$ từ bức xạ phông vi sóng vũ trụ [@planck2020]. Hai giá trị cách nhau 2,1 độ lệch chuẩn kết hợp.

Độ bất định của $H_0$ phần lớn đến từ $M$. Độ bất định 0,027 cấp sao của $M$ cho 0,89 km/s/Mpc, như ở Chương 4, và các siêu tân tinh cộng thêm phần còn lại theo tổng bình phương. Hệ số tương quan $-0.35$ đến từ hình dạng của đường cong. Một $\Omega_m$ lớn hơn uốn đường cong xuống ở $z$ lớn, còn một biểu thức trong ngoặc lớn hơn nâng nó lên ở mọi chỗ. Hai thứ bù trừ cho nhau. Khi $M$ bị tiên nghiệm giữ lại, biểu thức trong ngoặc lớn hơn nghĩa là $H_0$ nhỏ hơn. Ô (a) của @fig:mcm-lab cho thấy độ nghiêng ấy.

## Khi nào nó thất bại

Giá trị của $H_0$ thừa hưởng mọi giới hạn của bài thực hành ở Chương 4. Giá trị $M$ của SH0ES thuộc về một phép phân tích đường cong ánh sáng khác. Khoảng cách chừng 1,4 km/s/Mpc tới giá trị 73,04 của SH0ES là một chênh lệch hệ thống thuộc loại ấy (@sec:bay-hubble-lab).

Phép nén giả thiết rằng các môđun tuyến tính theo $\ln z$ giữa các nút. Đường cong qua các nút có $\chi^2 = 1615.5$ trên giản đồ đầy đủ, so với 1640,1 của $\Lambda$CDM phẳng. Hiệu số, 24,6, bằng $\chi^2$ của các nút, sai lệch không quá 0,3, nên các nút giữ được những gì mô hình cần. Một mô hình có những chi tiết hẹp hơn khoảng cách giữa các nút, tức một thừa số 1,22 theo $z$ hay nhỏ hơn, sẽ cần đến giản đồ đầy đủ.

Mô hình ở đây là $\Lambda$CDM phẳng. Khi kết hợp với dữ liệu khác, các siêu tân tinh của DES nghiêng về một năng lượng tối thay đổi theo thời gian [@des2024]. Khoảng cách 2,1 độ lệch chuẩn giữa bài thực hành và Planck có thể là một dấu hiệu của điều đó, hoặc của một sai số hệ thống chưa có trong ma trận hiệp phương sai. Các chuỗi không phân biệt được. Chúng lấy mẫu hậu nghiệm của mô hình được giao, và không nói gì về việc mô hình ấy có đúng hay không.

::: check chk:mcm-supernovae
1. Dùng $q_0 = \tfrac32 \Omega_m - 1$ để tìm $q_0$ ứng với $\Omega_m$ của bài thực hành. So sánh nó với giá trị $-0.449$ của Chương 4.
2. Độ bất định của $M$ là 0,027. Hãy chứng tỏ rằng nó cho khoảng 0,89 km/s/Mpc trong $H_0 = 71.6$.
3. Vì sao các nút không thể phân biệt $M$ với $H_0$?
:::
