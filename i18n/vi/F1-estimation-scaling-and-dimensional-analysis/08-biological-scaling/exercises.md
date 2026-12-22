---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/exercises.md
source_hash: "7cc5d088"
translator: agent:f1
reviewed_by: ""
---

## Sinh trưởng dị tốc và bề mặt

::: exercise exr:bio-factors {level=1 kind=computation}
(a) Một đại lượng tăng theo $m^{2/3}$. Khi khối lượng tăng 27 lần thì nó tăng bao nhiêu lần? (b) Một đại lượng khác tăng gấp đôi khi khối lượng tăng 16 lần. Tìm số mũ của nó. (c) Với các con vật cùng hình dạng, $m \propto L^{3}$. Chứng tỏ rằng $y \propto m^{\alpha}$ nghĩa là $y \propto L^{3\alpha}$.
:::

::: exercise exr:bio-crab-phase2 {level=2 kind=data}
Bảng của Huxley còn có các con cua lớn hơn, ở đó càng nặng bằng nửa phần thân còn lại hoặc hơn (@fig:bio-exr-crab). Dưới đây là 10 nhóm của giai đoạn thứ hai, tính bằng miligam [@huxley1932].

| $x$ | 872,4 | 983,1 | 1079,9 | 1165,5 | 1211,7 | 1291,3 | 1363,2 | 1449,1 | 1807,9 | 2235,0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 417,6 | 460,8 | 537,0 | 593,8 | 616,8 | 670,0 | 699,3 | 777,8 | 1009,1 | 1380,0 |

(a) Khớp đường thẳng cho $\log_{10} y$ theo $\log_{10} x$, rồi cho độ dốc kèm độ bất định chuẩn. (b) So nó với giá trị 1,255 của Huxley và với độ dốc của cua non. (c) Tìm tỉ phần $y/x$ của nhóm đầu và nhóm cuối. Sự lớn lên có còn dị tốc không?
:::

::: figure fig:bio-exr-crab {fig=f1-08-exr-crab width=0.8}
Cua non của Huxley với đường khớp của chúng, và cua lớn hơn ở giai đoạn thứ hai, cho @exr:bio-crab-phase2.
:::

::: exercise exr:bio-rubner-man {level=1 kind=computation}
Kleiber cho hằng số trong công thức Meeh ở người là $K = 12.3$ đêximét vuông cho mỗi $\mathrm{kg}^{2/3}$ [@kleiber1947]. (a) Tìm diện tích da của một người nặng 70 kg. (b) Tìm công suất lúc nghỉ của người ấy theo quy tắc của Rubner, 1000 kcal cho mỗi mét vuông mỗi ngày. (c) So sánh với định luật Kleiber.
:::

::: exercise exr:bio-sphere {level=1 kind=derivation}
Richet tính bề mặt những con thỏ của ông như thể chúng là những quả cầu có khối lượng riêng của nước [@kleiber1947]. (a) Chứng tỏ rằng quả cầu nước khối lượng $m$ kilôgam có diện tích $4.84\, m^{2/3}$ đêximét vuông. (b) Ở người, $K = 12.3$ theo cùng đơn vị. Da người lớn hơn bề mặt quả cầu cùng khối lượng bao nhiêu lần? (c) Nêu hai lí do.
:::

## Định luật Kleiber và dữ liệu

::: exercise exr:bio-residuals {level=2 kind=data}
@fig:bio-exr-residuals vẽ phần dư của phép khớp trong bài thực hành, kèm số thứ tự của mỗi nhóm trong bảng Kleiber. Các nhóm chim là gà mái (9), bồ câu (10) và chim gáy (13). (a) Dùng các phần dư của bạn để tìm phần dư trung bình của ba nhóm chim. (b) Tìm độ bất định chuẩn của nó từ độ lệch chuẩn $s$ của các phần dư trong bài thực hành. (c) Chim có nằm trên đường thẳng của thú không? (d) Vì sao dữ liệu không cho thấy chim và thú theo cùng một định luật?
:::

::: figure fig:bio-exr-residuals {fig=f1-08-exr-residuals width=0.8}
Phần dư của phép khớp ở @sec:bio-kleiber-lab, đánh số theo các hàng trong bảng Kleiber, cho @exr:bio-residuals.
:::

::: exercise exr:bio-local-exponent {level=2 kind=computation}
Parabol của @eq:bio-parabola, khớp với `mammal-bmr`, có $c_1 = 0.7179 \pm 0.0076$ và $c_2 = 0.0365 \pm 0.0054$. Hiệp phương sai của $c_1$ và $c_2$ là $7.1 \times 10^{-6}$. (a) Chứng tỏ rằng số mũ cục bộ là $c_1 + 2 c_2 \log_{10} m$. (b) Tìm nó ở 100 kg và ở 10 g, mỗi giá trị kèm độ bất định chuẩn. (c) Tính lại độ bất định ở 10 g mà bỏ qua hiệp phương sai. Vì sao hiệp phương sai lại quan trọng? (d) Ở những khối lượng nào thì số mũ cục bộ bằng 2/3 và bằng 3/4 (@fig:bio-exr-local)?
:::

::: figure fig:bio-exr-local {fig=f1-08-exr-local width=0.8}
Số mũ cục bộ của parabol khớp với các loài thú trong `mammal-bmr`, kèm dải một độ bất định chuẩn, cho @exr:bio-local-exponent.
:::

::: exercise exr:bio-two-point-error {level=2 kind=data}
Bảng Kleiber cho chuột cống cái 0,173 kg với 20,2 kcal mỗi ngày, và bò cái 388 kg với 6421 kcal mỗi ngày. (a) Tìm số mũ chỉ từ hai nhóm này. (b) Ước lượng độ bất định của nó từ độ tản mát $s$ trong bài thực hành. (c) So sánh với phép khớp cả 13 nhóm.
:::

::: exercise exr:bio-best-intercept {level=3 kind=derivation}
Khớp đường thẳng $Y = a + \alpha X$ có độ dốc cố định $\alpha$ với $n$ điểm. (a) Chứng tỏ rằng tung độ gốc tốt nhất là trung bình của $Y - \alpha X$. (b) Chứng tỏ rằng tổng bình phương các phần dư là $S(\alpha) = S_\text{min} + S_{XX} (\alpha - \hat\alpha)^{2}$. (c) Trong bài thực hành, $S_\text{min} = 0.012257$ và $S(3/4) = 0.015649$, với $\hat\alpha = 0.7376$. Tìm $S_{XX}$, rồi từ đó tìm độ bất định chuẩn của độ dốc.
:::

## Các mô hình và những chiếc đồng hồ của cơ thể

::: exercise exr:bio-network-count {level=1 kind=computation}
Một mạng tách mỗi ống làm ba (@fig:bio-exr-network). (a) Cấp 2 có bao nhiêu ống? (b) Tìm $\beta$ và $\gamma$ theo các quy tắc ở @sec:bio-models. (c) Cấp cuối cùng của một mạng như thế là $k = 10$. Nó có bao nhiêu mao mạch? (d) Chứng tỏ rằng tổng tiết diện các ống như nhau ở mọi cấp.
:::

::: figure fig:bio-exr-network {fig=f1-08-exr-network width=0.5}
Một mạng tách mỗi ống làm ba, cho @exr:bio-network-count.
:::

::: exercise exr:bio-elastic {level=2 kind=derivation}
Hai cột theo sự đồng dạng đàn hồi (@fig:bio-exr-elastic). Cột thứ hai dài gấp 4 lần và dày gấp 8 lần cột thứ nhất. (a) Chứng tỏ rằng chúng tuân theo @eq:bio-elastic. (b) Tìm tỉ số khối lượng của chúng. (c) Kiểm tra $d \propto m^{3/8}$ và $l \propto m^{1/4}$ với tỉ số ấy. (d) Nếu hình dạng giữ nguyên thì với tỉ số khối lượng này, mỗi độ dài tăng bao nhiêu lần?
:::

::: figure fig:bio-exr-elastic {fig=f1-08-exr-elastic width=0.5}
Hai cột đồng dạng đàn hồi, cho @exr:bio-elastic.
:::

::: exercise exr:bio-network-volume {level=3 kind=derivation}
Trong mạng ở @sec:bio-models, máu trong các ống cấp $k$ có thể tích $V_k = n^{k} \pi r_k^{2} l_k$. (a) Chứng tỏ rằng $V_k = V_0\, n^{-k/3}$. (b) Cộng thể tích của cả $N + 1$ cấp, rồi chứng tỏ rằng khi có nhiều cấp thì tổng là $V_0/(1 - n^{-1/3})$. Tìm hệ số này với $n = 2$. (c) Chứng tỏ rằng $V_0 \propto N_\mathrm{c}^{4/3}$ khi các mao mạch cùng cỡ, từ đó suy ra @eq:bio-network.
:::

::: exercise exr:bio-mouse-food {level=2 kind=estimation}
Ước lượng lượng thức ăn khô mà chuột nhắt nhà 20 g ăn mỗi ngày. Giả sử lúc nghỉ nó theo định luật Kleiber, và công suất trung bình cả ngày gấp 3 lần mức ấy. Lấy 15 kJ cho mỗi gam thức ăn khô. Cho cả lượng thức ăn theo tỉ phần khối lượng chuột, rồi so với chuột chù ở @ex:bio-shrew-elephant.
:::

::: exercise exr:bio-human-beats {level=2 kind=computation}
Một người có nhịp tim lúc nghỉ 70 lần mỗi phút và sống 80 năm. (a) Tìm số nhịp tim trong đời người ấy. (b) Tìm nhịp tim của người nặng 70 kg theo định luật Brody. (c) So số nhịp tim ở (a) với trung vị của các loài thú. (d) Với số nhịp bằng trung vị thì người ấy sống được bao lâu?
:::
