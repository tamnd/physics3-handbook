---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/01-probability-for-data/summary.md
source_hash: "b3aaed51"
translator: agent:m1ch08
reviewed_by: ""
---

- Dữ liệu mở của CMS chứa 278 sự kiện bốn lepton từ năm 2011 và 2012. Gần 125 GeV, một khoảng 3 GeV chứa 7 sự kiện, trong khi các khoảng bên cạnh chứa từ 0 đến 3. Câu hỏi của chương là riêng sự ngẫu nhiên thì bao lâu mới làm được như thế.
- Một xác suất được hiểu là một tần suất, tức tỉ lệ các lần thử đạt trong một chuỗi dài, hoặc là một mức độ tin tưởng vào một mệnh đề, chẳng hạn giá trị của một khối lượng. Cả hai cách hiểu đều tuân theo quy tắc cộng $P(A) + P(\bar{A}) = 1$ và quy tắc nhân $P(A \text{ và } B) = P(A \mid B)\,P(B)$. Định lí Bayes biến $P(B \mid A)$ thành $P(A \mid B)$. Một phép nhận dạng nhận một electron thật với xác suất 0,95 và một vết giả với 0,01 cho $P(\text{thật} \mid \text{đạt}) = 0.913$ khi một ứng viên trong mười là thật, và 0,49 khi một trong một trăm là thật. Tỉ lệ nền quan trọng không kém phép thử, và $P(B \mid A)$ không phải là $P(A \mid B)$.
- Hiệu suất chọn lọc $\varepsilon$ là xác suất để một phép chọn lọc nhận cái nó cần nhận. Bốn lepton được tìm thấy độc lập với $\varepsilon = 0.95$ cho $\varepsilon^4 = 0.81$. Số lần đạt trong $n$ lần thử độc lập tuân theo phân bố nhị thức, với giá trị trung bình $n\varepsilon$ và phương sai $n\varepsilon(1 - \varepsilon)$. Một hiệu suất đo từ $k$ lần đạt trong $n$ lần thử là $\hat\varepsilon = k/n$, với $u(\hat\varepsilon) = \sqrt{\hat\varepsilon(1 - \hat\varepsilon)/n}$. Một phép gắn thẻ và thăm dò mô phỏng với 940 lần đạt trong 1000 cho $0.940 \pm 0.008$, và 2000 lần chạy mô phỏng xác nhận độ rộng ấy. Khi cả $n$ lần thử đều đạt, tỉ lệ trượt nhỏ hơn $3/n$ ở mức 95 phần trăm: 0,15 với 20 lần thử, so với giá trị chính xác 0,139.
- Phân bố Poisson của F2 là phân bố nhị thức của rất nhiều lần thử, mỗi lần hiếm khi thành công, với $\mu = n\varepsilon$. Các số đếm Poisson độc lập cộng lại thành một số đếm Poisson có giá trị trung bình bằng tổng các giá trị trung bình. Vậy sáu số đếm của ba trạng thái cuối và hai năm gộp lại thành 12 sự kiện của cửa sổ từ 121 đến 130 GeV, với giá trị trung bình $\mu = s + b$. Các dải biên từ 103 đến 118 GeV và từ 133 đến 148 GeV chứa 14 sự kiện trong 30 GeV, cho phông $b = 4.2 \pm 1.12$ trong 9 GeV của cửa sổ. Các dải biên đối xứng cho kết quả đúng với một phông tăng theo đường thẳng.
- Xác suất đuôi $P(k \ge 12 \mid 4.2) = 0.00137$ cho biết riêng phông cho 12 sự kiện trở lên khoảng một lần trong 730 lần lặp lại. Mã cộng đuôi từ $N$ trở lên, vì 1 trừ một tổng gần 1 làm mất chữ số. Trên khoảng $b \pm u(b)$, đuôi chạy từ 0,00009 đến 0,0087, và các dải biên hợp lí khác cho $4.5 \times 10^{-6}$ hoặc 0,0024. Khoảng chứa 7 sự kiện trên phông 1,4 có đuôi 0,00062, nhưng một trong 37 khoảng đạt tới đuôi ấy với xác suất 0,023. Đuôi là xác suất của dữ liệu khi không có tín hiệu, không phải xác suất để không có tín hiệu.

- Phân bố Poisson có giá trị trung bình lớn thì gần với một phân bố Gauss, và $P(k \ge N \mid \mu) \approx 1 - \Phi(z)$ với $z = (N - \tfrac{1}{2} - \mu)/\sqrt{\mu}$. Với 12 trên 4,2, công thức cho $1.84 \times 10^{-4}$, nhỏ đi 7,5 lần, và 19 lần nếu bỏ nửa số đếm. Một số đếm ở xa 3,8 độ lệch chuẩn vẫn có đuôi Poisson gấp 2,08 lần đuôi Gauss khi $\mu = 100$, và 1,31 lần khi $\mu = 1000$. Cùng 12 sự kiện ấy là 3,8 độ lệch chuẩn của phông, nhưng chỉ là 3,0 khi tính như một xác suất đuôi.
- Biến dạng đã làm trắng của LIGO Hanford quanh GW150914, 16 711 680 mẫu, là Gauss tới 5 độ lệch chuẩn: có 9 mẫu ngoài 5 trong khi kì vọng 9,58. Ba trong 9 mẫu ấy đến từ một nhiễu đột biến và nằm ngoài 8, nơi phân bố Gauss chỉ kì vọng $2.1 \times 10^{-8}$. Xét từng mẫu, sóng chỉ đạt 5,32, kém cả nhiễu ngẫu nhiên ở chỗ khác; một bộ lọc phối hợp mới tìm ra nó. Phép trượt thời gian đo đuôi của nhiễu trên dữ liệu, như các dải biên đo phông. Một độ phân tán bền vững, 1,4826 lần trung vị của khoảng cách tới trung vị, không bị mấy giá trị ở xa làm xê dịch.
- Khối lượng của bốn lepton là $m_{4\ell}^2 = (\sum E_i)^2 - |\sum \mathbf{p}_i|^2$, như nhau trong mọi hệ quy chiếu. Một sự kiện bốn muon cho 141,85 GeV năng lượng, 66,4 GeV động lượng và 125,34 GeV khối lượng. Một hàm $y = g(x)$ luôn tăng hoặc luôn giảm có mật độ $f_y = f_x/|\mathrm{d}y/\mathrm{d}x|$. Một góc phân bố đều, biến đổi theo $m = M + (\Gamma/2)\tan\varphi$, cho hình dạng Breit-Wigner của một cộng hưởng, với độ rộng toàn phần $\Gamma$ tại nửa cực đại.
- Độ phân giải của máy dò là độ phân tán của giá trị đo quanh giá trị thật do máy dò gây ra. 47 sự kiện của đỉnh Z có độ phân tán bền vững $2.49 \pm 0.45$ GeV, so với 1,63 GeV của vạch tự nhiên. Một phép mô phỏng cho độ phân giải $\sigma_\mathrm{det} \approx 1.5$ GeV, trong khoảng chừng 0,9 đến 2,1 GeV, tức 1,6 phần trăm của khối lượng. Các độ rộng của phân bố Breit-Wigner không cộng theo cầu phương.
- Trong bài thực hành, một chương trình Go đọc sáu tệp CSV của CMS theo tên cột, dựng lại cả 278 khối lượng trong phạm vi 0,01 GeV và đếm lại được 12 sự kiện trong cửa sổ và 14 trong các dải biên.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(A)$ | xác suất của mệnh đề $A$ | @sec:prb-rules |
| $\bar{A}$ | phủ định của $A$ | @sec:prb-rules |
| $P(A \mid B)$ | xác suất của $A$ khi biết $B$ đúng | @sec:prb-rules |
| $\varepsilon$ | hiệu suất chọn lọc | @sec:prb-binomial |
| $\varepsilon_{4\ell}$ | hiệu suất của cả một sự kiện bốn lepton | @sec:prb-binomial |
| $n$ | số lần thử | @sec:prb-binomial |
| $k$ | số lần đạt, hoặc một số đếm | @sec:prb-binomial |
| $\bar{k}$ | giá trị trung bình của $k$ | @sec:prb-binomial |
| $\sigma$ | độ lệch chuẩn của $k$ | @sec:prb-binomial |
| $\hat\varepsilon$ | ước lượng $k/n$ của một hiệu suất | @sec:prb-binomial |
| $u$ | một độ bất định chuẩn | @sec:prb-binomial |
| $\mu$ | giá trị trung bình của một số đếm Poisson | @sec:prb-poisson |
| $s$ | tín hiệu kì vọng trong một cửa sổ | @sec:prb-poisson |
| $b$ | phông kì vọng trong một cửa sổ | @sec:prb-poisson |
| $N_\mathrm{sb}$ | số sự kiện trong các dải biên | @sec:prb-poisson |
| $w$ | độ rộng của cửa sổ theo khối lượng | @sec:prb-poisson |
| $w_\mathrm{sb}$ | tổng độ rộng của các dải biên | @sec:prb-poisson |
| $N$ | số đếm quan sát được trong cửa sổ | @sec:prb-poisson |
| $z$ | một độ lệch tính theo đơn vị độ lệch chuẩn | @sec:prb-gaussian |
| $\Phi(z)$ | xác suất để một biến Gauss có giá trị trung bình 0 và độ lệch chuẩn 1 nằm dưới $z$ | @sec:prb-gaussian |
| $h(t)$ | biến dạng của một máy dò sóng hấp dẫn | @sec:prb-gaussian |
| $m_{4\ell}$ | khối lượng của bốn lepton, tính bằng năng lượng nghỉ | @sec:prb-transform |
| $E_i$ | năng lượng của lepton $i$ | @sec:prb-transform |
| $\mathbf{p}_i$ | động lượng của lepton $i$, viết dưới dạng $pc$ | @sec:prb-transform |
| $M$ | khối lượng tại đỉnh của một cộng hưởng | @sec:prb-transform |
| $\Gamma$ | độ rộng toàn phần tại nửa cực đại của một cộng hưởng | @sec:prb-transform |
| $\sigma_\mathrm{det}$ | độ phân giải của máy dò | @sec:prb-transform |
| $\sigma_\mathrm{r}$ | độ lệch chuẩn bền vững | @sec:prb-transform |
