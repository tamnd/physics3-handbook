---
title: "Thực hành: hằng số Hubble từ siêu tân tinh"
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/06-bay-hubble-lab.md
source_hash: "81237517"
translator: agent:m1ch08
reviewed_by: ""
---

Các siêu tân tinh cố định độ dời $\Delta$, còn các sao Cepheid cố định cấp sao tuyệt đối $M$. Gộp lại, chúng cho $H_0$. Hai giá trị nổi tiếng không khớp nhau. Bức xạ nền vi sóng vũ trụ cùng mô hình chuẩn cho 67,4 km/s/Mpc [@planck2020]. Các sao Cepheid và siêu tân tinh của SH0ES cho 73,04 [@riess2022]. Các siêu tân tinh của DES-SN5YR rơi vào đâu, và bạn chắc chắn được tới mức nào?

::: lab lab:bay-hubble (Hằng số Hubble từ các siêu tân tinh của DES-SN5YR) {kind=data data=des-sn5yr}
*Mục tiêu.* Tìm hậu nghiệm của $H_0$ từ các môđun khoảng cách của DES-SN5YR và cấp sao tuyệt đối của SH0ES, sau khi lấy tích phân bỏ $q_0$ và $M$. Đưa ra một giá trị trung tâm cùng các khoảng khả tín, rồi so sánh với Planck và SH0ES. Tìm xem đầu vào nào quyết định độ bất định, và vì sao kết quả khác với kết quả của SH0ES.

*Dụng cụ.* Một máy tính có Go. Gói `examples/F6/posterior` và tệp trích `data/F6/des-sn5yr/extract/hd.csv` của giản đồ Hubble; nguồn và giấy phép của tệp nằm trong tệp `CITATION.md` bên cạnh.

*Các bước.*

1. Đọc 955 siêu tân tinh dưới $z = 0.5$ bằng `ReadSN`.
2. Tính hậu nghiệm của $\Delta$ và $q_0$ trên lưới của @sec:bay-grid, gồm 128 nhân 120 ô, và kiểm tra rằng `Edge` nhỏ hơn $10^{-3}$.
3. Lấy tích phân bỏ $q_0$ bằng `MarginalX`, như ở @sec:bay-marginal.
4. Lấy tiên nghiệm Gauss cho $M$ với trung bình $-19.253$ và độ lệch chuẩn 0,027 [@riess2022], và tiên nghiệm phẳng cho $H_0$. Tính hậu nghiệm của $H_0$ theo @eq:bay-h0-post ở dưới, trên 1000 ô từ 60 đến 85.
5. Đưa ra trung bình, độ lệch chuẩn và trung vị của nó, cùng các khoảng mật độ cao nhất ở mức 68 và 95 phần trăm. Tìm xác suất để $H_0$ lớn hơn 73,04 và nhỏ hơn 67,4.
6. Thay vào đó, truyền hai độ bất định qua @eq:bay-h0 và so sánh.
7. Lặp lại bước 4 với $q_0$ cố định ở $-0.55$, rồi chỉ với 197 siêu tân tinh dưới $z = 0.1$ và $q_0$ cố định ở $-0.449$.
:::

Giải @eq:bay-offset để tìm hằng số Hubble:
$$ H_0 = 70 \times 10^{(M - M_{70} - \Delta)/5} \ \text{km/s/Mpc} . $$ {#eq:bay-h0}
Một giá trị của $H_0$ và một giá trị của $M$ cố định $\Delta$, và các siêu tân tinh cho xác suất của $\Delta$ đó. Lấy tích phân theo $M$ với tiên nghiệm của nó:
$$ p(H_0 \mid D) \propto \int L\big(\Delta(H_0, M)\big)\, p(M)\, \mathrm{d}M , $$ {#eq:bay-h0-post}
trong đó $L(\Delta)$ là hàm hợp lí của các siêu tân tinh sau khi đã lấy tích phân bỏ $q_0$. Với tiên nghiệm phẳng theo $\Delta$, nó có hình dạng của hậu nghiệm biên của $\Delta$. Chương trình đọc giá trị của nó giữa các ô của lưới. Chương trình lấy tổng trên 200 ô của $M$, trải sáu độ lệch chuẩn về mỗi phía:

```go file=examples/F6/posterior/posterior.go region=lab
// MSH0ES is the absolute magnitude of a type Ia supernova that the SH0ES team calibrated with Cepheids
// (Riess and others, 2022), and USH0ES its uncertainty.
const (
    MSH0ES = -19.253
    USH0ES = 0.027
)

// PostH0 returns the posterior of H0 on n cells from lo to hi, with a flat prior on H0. The likelihood
// of the supernovae enters through delta, the posterior of the offset with q0 integrated out. The
// absolute magnitude has a Gaussian prior of mean m and width um, and is integrated out on nm cells
// across six widths on either side.
func PostH0(delta Grid, m, um, lo, hi float64, n, nm int) Grid {
    dm := 12 * um / float64(nm)
    return Posterior(func(h float64) float64 {
        s := 0.0
        for k := 0; k < nm; k++ {
            mk := m - 6*um + (float64(k)+0.5)*dm
            z := (mk - m) / um
            s += delta.At(mk-M70-5*math.Log10(h/70)) * math.Exp(-z*z/2)
        }
        return math.Log(s)
    }, lo, hi, n)
}
```

## Bạn sẽ thấy gì

Phép kiểm thử `TestHubble` chạy các bước trên các môđun thật:

| Đại lượng | Giá trị (km/s/Mpc) |
| --- | --- |
| Trung bình và độ lệch chuẩn | $71.27 \pm 0.93$ |
| Trung vị | 71,26 |
| Khoảng mật độ cao nhất, 68 phần trăm | 70,33 đến 72,17 |
| Khoảng mật độ cao nhất, 95 phần trăm | 69,45 đến 73,10 |
| Truyền qua @eq:bay-h0 | $71.25 \pm 0.93$ |
| $q_0$ cố định ở $-0.55$ | 72,13 |
| Dưới $z = 0.1$, $q_0$ cố định ở $-0.449$ | 71,01 |

Hậu nghiệm gần như có dạng Gauss, và phép truyền độ bất định cho cùng kết quả. Xác suất để $H_0$ lớn hơn 73,04 là 0,029, và xác suất để nó nhỏ hơn 67,4 thì dưới $10^{-4}$. Giá trị của Planck nằm dưới trung bình của hậu nghiệm này 4,2 độ lệch chuẩn, còn giá trị của SH0ES nằm trên 1,9. @fig:bay-hubble vẽ hậu nghiệm và các giá trị khác.

::: figure fig:bay-hubble {fig=f6-04-hubble width=1}
Hằng số Hubble từ DES-SN5YR. (a) Hậu nghiệm của $H_0$ từ 955 siêu tân tinh dưới $z = 0.5$, sau khi lấy tích phân bỏ $q_0$ và $M$, với tiên nghiệm phẳng cho $H_0$. Dải tô đậm là khoảng mật độ cao nhất ở mức 68 phần trăm, từ 70,33 đến 72,17 km/s/Mpc. Hai thanh phía trên đường cong là của Planck, $67.4 \pm 0.5$, và SH0ES, $73.04 \pm 1.04$. (b) Năm giá trị của $H_0$ cùng độ lệch chuẩn của chúng: Planck, lát cắt ở $q_0 = -0.55$, 197 siêu tân tinh dưới $z = 0.1$, hậu nghiệm biên của ô (a), và SH0ES. Cả ba giá trị từ DES dùng cùng một $M$.
:::

Đầu vào nào quyết định độ bất định? Hãy truyền riêng từng đầu vào. Độ bất định của $M$, 0,027, cho 0,89 km/s/Mpc. Độ bất định của $\Delta$, 0,0082, cho 0,27. Cộng bình phương, chúng thành 0,93 của bảng. Vậy 955 siêu tân tinh cố định $H_0$ tới dưới 0,4 phần trăm, còn các sao Cepheid tới 1,2 phần trăm. Thêm siêu tân tinh gần như không giúp gì; chỉ một phép hiệu chuẩn $M$ tốt hơn mới giúp được.

Hai lát cắt của bước 7 cho thấy giá trị này không dựa vào các siêu tân tinh ở xa hay vào khai triển của @eq:bay-dl. Riêng 197 siêu tân tinh gần cho 71,01, với 0,26 đến từ các siêu tân tinh. Cố định $q_0$ ở giá trị của mô hình chuẩn đẩy kết quả lên 0,9, qua mối tương quan của @sec:bay-marginal.

## Khi nào nó thất bại

Vì sao lại là 71 mà không phải 73,04 của SH0ES, khi dùng cùng một $M$? Cả hai kết quả đều dùng $M = -19.253$. Thay đổi $M$ đẩy cả hai lên hoặc xuống cùng nhau, nên độ bất định của nó không thể mở ra khoảng cách giữa chúng. Với $\Delta$ của DES, một giá trị $M = -19.199$ sẽ cho 73,04. Khoảng cách 0,054 cấp sao này lớn hơn sáu lần độ bất định của $\Delta$. Đó không phải là may rủi.

Nguyên nhân nằm ở các bước trước hậu nghiệm. Một thang cấp sao chỉ có nghĩa cùng với phép chuẩn hoá đã tạo ra nó. Phép chuẩn hoá ấy gồm phép khớp từng đường cong ánh sáng, cùng các hiệu chỉnh cho độ rộng, màu và sự chọn lọc của cuộc khảo sát. Giá trị $M$ của SH0ES là điểm không của tập hợp Pantheon+. Nhóm SH0ES đo các thiên hà chủ chứa sao Cepheid và dòng Hubble gần của chúng, giữa $z = 0.023$ và 0,15, với chính phép chuẩn hoá ấy [@riess2022]. DES khớp và hiệu chỉnh các đường cong ánh sáng bằng phép phân tích riêng của mình, trên một mẫu khác [@des2024]. Một giá trị $M$ chỉ mang sang được khi các thiên thể hiệu chuẩn và các siêu tân tinh ở xa đi qua cùng một phép phân tích. Bài thực hành này ghép hai phép phân tích, và chỗ ghép là bước yếu nhất của nó. Muốn đo $H_0$ đúng cách từ DES, các thiên hà chủ chứa sao Cepheid phải đi qua phép phân tích của DES. Khoảng chênh 1,8 km/s/Mpc giữa bài thực hành này và SH0ES là một sai khác hệ thống kiểu ấy, không phải sai khác thống kê.

Bảng còn có những giới hạn khác. Các độ bất định chỉ là thống kê, trong khi DES còn công bố một ma trận hiệp phương sai của sai số hệ thống, mà Chương 5 sẽ dùng. Độ giật được cố định bằng 1. Tiên nghiệm phẳng cho $H_0$ hầu như không quan trọng: một tiên nghiệm phẳng theo $\ln H_0$ dịch trung bình đi 0,01 (@exr:bay-hubble-prior). Chương 13 hỏi một tập các giá trị không khớp nhau như thế có nghĩa gì, và khi nào có thể gộp chúng lại.

::: check chk:bay-hubble
1. Dùng @eq:bay-h0 để tìm $H_0$ với $\Delta = 0.0317$ và $M = -19.253$.
2. Độ bất định của $M$ giảm một nửa và không có gì khác thay đổi. Độ bất định mới của $H_0$ khoảng bao nhiêu?
3. Vì sao độ bất định của $M$ không giải thích được khoảng cách giữa bài thực hành này và SH0ES?
:::
