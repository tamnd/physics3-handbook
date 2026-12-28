---
title: "Thực hành: khối lượng của đỉnh"
source: content/F6-data-analysis-for-physicists/02-likelihood/07-lik-higgs-lab.md
source_hash: "820810a1"
translator: agent:m1ch08
reviewed_by: ""
---

Các mục trước đã dựng phép khớp từng phần một. Bài thực hành này ghép các phần lại trên các sự kiện CMS và hỏi đáp số phụ thuộc bao nhiêu vào những lựa chọn dọc đường. Đáp số của bạn cần đi kèm khoảng của nó, và bạn cần biết lựa chọn nào đã làm nó dịch chuyển.

::: lab lab:lik-higgs (Khối lượng của đỉnh từ các sự kiện CMS) {kind=data data=cms-higgs4l}
*Mục tiêu.* Khớp một đỉnh Gauss có độ rộng cố định trên phông phẳng với khối lượng bốn lepton từ 110 đến 150 GeV, không chia khoảng. Đưa ra $\hat M$ cùng khoảng hợp lí của nó. Tìm xem kết quả dịch chuyển thế nào theo độ rộng của đỉnh và theo miền khớp. Kiểm tra khoảng bằng dữ liệu mô phỏng.

*Dụng cụ.* Một máy tính có Go. Tệp trích `events.csv` của bộ dữ liệu, đọc bằng gói `fourlep` của bài thực hành Chương 1 [@mccauley2019].

*Các bước.*

1. Đọc các sự kiện và giữ các khối lượng từ 110 đến 150 GeV. Kiểm tra rằng có 28 sự kiện.
2. Viết mật độ của @eq:lik-peak-bg với thừa số $A(M)$. Viết một phép thử rằng diện tích của nó từ 110 đến 150 GeV bằng 1, với $s = 0.3$ và $M$ = 111, 125 và 149,5 GeV.
3. Viết hàm cho $s$ tốt nhất tại một $M$ cho trước, và phép dò theo $M$. Thử chúng trên 2800 sự kiện mô phỏng có đỉnh ở 125 GeV.
4. Khớp 28 sự kiện với $\sigma = 2$ GeV. Tìm $\hat M$, $\hat s$ và khoảng hợp lí của $M$.
5. Khớp lại với $\sigma = 1.5$ GeV và với $\sigma = 2.5$ GeV.
6. Khớp lại từ 105 đến 155 GeV, và từ 115 đến 135 GeV, với $\sigma = 2$ GeV.
7. Rút 1000 bộ dữ liệu mô phỏng tại $\hat M$ và $\hat s$ của bạn, khớp từng bộ, và đếm xem khoảng chứa $\hat M$ của bạn thường đến đâu.
8. So kết quả của bạn với khối lượng của boson ngày nay, $125.20 \pm 0.11$ GeV [@navas2024], và với giá trị trong bài báo khám phá của CMS, $125.3 \pm 0.4\,(\text{stat}) \pm 0.5\,(\text{syst})$ GeV [@chatrchyan2012].
:::

## Một cách viết phép khớp

Gói `higgs4l` chứa một lời giải cho các bước 2 đến 4, và `Fit` nối các phần lại với nhau. Với mỗi $M$, nó hỏi `Best` về $s$ tốt nhất, rồi dò trên đường cong đó để tìm đỉnh và độ giảm $1/2$:

```go file=examples/F6/higgs4l/higgs4l.go region=fit
// Fit returns the peak position M and the fraction s that make ln L
// largest for the masses m, and the interval of M where ln L, taken at
// the best s for each M, has fallen by 1/2 from its top.
func (p Model) Fit(m []float64) (M, s, lo, hi float64) {
    curve := func(M float64) float64 {
        _, l := p.Best(m, M)
        return l
    }
    M, _ = Max(curve, p.Lo, p.Hi, 0.25)
    s, _ = p.Best(m, M)
    lo, hi = likelihood.Interval(curve, M, 0.05, p.Lo, p.Hi)
    return M, s, lo, hi
}
```

Phép thử của bước 2 là `TestDensity`; nó lấy tích phân mật độ bằng quy tắc Simpson, và diện tích ra 1 đến chín chữ số thập phân. Bước 3 là phép thử với đáp số đã biết ở @sec:lik-binned-unbinned. Dữ liệu mô phỏng của bước 7 làm như ở @sec:lik-toys.

## Bạn sẽ tìm thấy gì

Phép thử `TestCMS` làm các bước 4 đến 6:

| Lựa chọn | Số sự kiện | $\hat M$ (GeV) | Khoảng hợp lí (GeV) | $\hat s$ |
| --- | --- | --- | --- | --- |
| 110 đến 150 GeV, $\sigma = 2$ GeV | 28 | 124,64 | 123,31 đến 126,05 | 0,253 |
| $\sigma = 1.5$ GeV | 28 | 125,41 | 124,32 đến 126,35 | |
| $\sigma = 2.5$ GeV | 28 | 124,25 | 122,91 đến 125,67 | |
| 105 đến 155 GeV | 32 | 124,60 | 123,30 đến 125,97 | 0,230 |
| 115 đến 135 GeV | 15 | 124,28 | 123,24 đến 125,48 | 0,656 |

Miền khớp hầu như không quan trọng. Miền 50 GeV cho gần đúng kết quả của miền 40 GeV, và miền 20 GeV làm nó dịch 0,36 GeV. Độ rộng của đỉnh quan trọng hơn. Từ 1,5 đến 2,5 GeV, $\hat M$ dịch từ 125,41 xuống 124,25 GeV, gần bằng nửa độ dài của khoảng. Một đỉnh hẹp bám theo cụm chặt bốn sự kiện từ 125,2 đến 125,5 GeV. Một đỉnh rộng ôm thêm cả ba sự kiện gần 122 GeV. Độ rộng không được biết rõ, vì Chương 1 chỉ xác định được độ phân giải tại Z trong khoảng từ 0,9 đến 2,1 GeV. Vậy độ rộng góp thêm một độ bất định riêng, một độ bất định hệ thống, mà Chương 8 đưa vào kết quả.

::: figure fig:lik-lab-fit {fig=f6-02-lab-fit width=1}
Các phép khớp của bài thực hành vẽ trên số đếm của các sự kiện CMS; các khoảng chỉ dùng để vẽ dữ liệu, còn phép khớp dùng từng sự kiện. (a) 28 sự kiện từ 110 đến 150 GeV trong các khoảng 2 GeV, với đỉnh khớp được ở 124,64 GeV trên phông phẳng, mức phông vẽ nét đứt. (b) 47 sự kiện của đỉnh Z trong các khoảng 1 GeV, với đường Breit-Wigner bị nhòe bởi độ phân giải 1,5 GeV, đỉnh của nó ở 90,63 GeV.
:::

@fig:lik-lab-fit vẽ phép khớp trên các số đếm, bên cạnh phép khớp đỉnh Z của @sec:lik-intervals. Mọi khoảng trong bảng đều chứa 125,20 GeV, khối lượng của boson ngày nay. Khoảng của ta rộng hơn ba lần độ bất định thống kê của CMS năm 2012. Bài báo đã kết hợp hai kênh phân rã, với nhiều sự kiện hơn hẳn ở kênh hai photon. Nó cũng lấy hình dạng của tín hiệu và của phông từ một mô phỏng chi tiết của máy dò [@chatrchyan2012].

## Khi nào nó thất bại

Phông phẳng và độ rộng cố định là những phỏng đoán, và bảng cho thấy độ rộng làm đáp số dịch chuyển. Một phép khớp tốt hơn sẽ lấy hình dạng phông từ mô phỏng và cho độ rộng thay đổi trong giới hạn mà đỉnh Z cho phép. Chương 8 chỉ cách làm.

Tệp trích chỉ giữ các sự kiện đã qua một phép chọn. Bản ghi lưu ý rằng nó không phù hợp cho một phân tích vật lí đầy đủ [@mccauley2019]. Phép khớp dạy phương pháp; nó không đo khối lượng.

Khoảng ở đây chỉ là khoảng thống kê: nó cho biết kết quả sẽ tản mát bao nhiêu nếu thí nghiệm được lặp lại với cùng mô hình. Nó không nói gì về một mô hình sai.

::: check chk:lik-lab
1. Vì sao phép thử của bước 2 phải thử $M = 111$ GeV, chứ không chỉ $M = 125$ GeV?
2. Phép khớp từ 115 đến 135 GeV cho $\hat s = 0.656$ của 15 sự kiện. Đỉnh của nó chứa bao nhiêu sự kiện, và so với phép khớp chính thì thế nào?
3. Kết quả thay đổi nhiều hơn theo độ rộng của đỉnh hay theo miền khớp?
:::
