---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/solutions.md
source_hash: "f3727ed5"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bio-ready
1. $\log_{10} 2000 = 3.30$ và $\log_{10} 0.05 = -1.30$.
2. $16^{3/4} = 8$, nên $y$ tăng 8 lần.
3. Độ dốc là $(\log_{10} 30 - \log_{10} 3)/(\log_{10} 100 - \log_{10} 1) = 1/2$.
:::

::: answer chk:bio-allometry
1. $3^{1.6} = 5.8$.
2. Dị tốc, vì số mũ khác 1. Số mũ nhỏ hơn 1, nên bộ phận ấy chiếm phần nhỏ dần trong cơ thể.
3. Tỉ số đường kính trên chiều dài tăng theo $m^{0.01}$, tức $1000^{0.01} = 1.07$ lần. So với chiều dài, xương chỉ dày hơn 7 %.
:::

::: answer chk:bio-kleiber
1. $(600/50)^{3/4} = 12^{3/4} = 6.4$ lần.
2. Không. Định luật cho $3.475 \times 4^{3/4} = \qty{9.8}{W}$. Hai loài cao hơn mức ấy 22 % và 53 %, vẫn trong độ tản mát cỡ 1,5 lần của một loài.
3. Đường của thú trên các trục logarit bị cong. Độ dốc cục bộ nhỏ hơn ở các khối lượng nhỏ, mà bảng của Kleiber lại có ít con vật nhỏ và nhiều con vật lớn.
:::

::: answer chk:bio-models
1. $l \propto m^{1/4}$ và $d \propto m^{3/8}$. Vậy chân dài hơn $16^{1/4} = 2$ lần và dày hơn $16^{3/8} = 2.83$ lần.
2. $\beta = 4^{-1/2} = 0.50$ và $\gamma = 4^{-1/3} = 0.63$.
3. Giả thiết thứ hai: mao mạch như nhau ở mọi con vật. Nếu con vật lớn có mao mạch lớn hơn thì mỗi mao mạch dẫn lưu lượng lớn hơn. Công suất sẽ không còn tỉ lệ với $N_\mathrm{c}$, và số mũ sẽ đổi.
:::

::: answer chk:bio-life-times
1. $(70/0.025)^{1/4} = 2800^{1/4} = 7.3$ lần.
2. Định luật Brody cho $217 \times 400^{-0.27} = \qty{43}{min^{-1}}$. Con vật thấp hơn mức ấy 7 %, nên gần với định luật.
3. Nhịp tim giảm khoảng theo $m^{-1/4}$, còn tuổi thọ tăng khoảng theo $m^{1/4}$. Trong tích, hai số mũ gần như triệt tiêu nhau. Theo dữ liệu, $-0.27 + 0.196 = -0.074$.
:::

::: answer chk:bio-kleiber-lab
1. $1632 \times 4184/86400 = \qty{79.0}{W}$.
2. Phương sai của một phần dư là $0.020/10 = 0.0020$, nên độ bất định là $\sqrt{0.0020/8.0} = 0.016$.
3. Hai điểm chênh nhau 1 theo $X$, nên sai số vào khoảng $\sqrt{2} \times 0.033 = 0.05$.
:::

## Bài tập

::: answer exr:bio-factors
(a) 9. (b) $1/4$.
:::

::: solution exr:bio-factors
(a) $27^{2/3} = 9$.

(b) $16^{\alpha} = 2$ cho $\alpha = \ln 2/\ln 16 = 1/4$.

(c) $y \propto m^{\alpha} \propto (L^{3})^{\alpha} = L^{3\alpha}$.
:::

::: answer exr:bio-crab-phase2
(a) $1.274 \pm 0.024$. (b) Cao hơn giá trị của Huxley 0,8 độ bất định chuẩn, và thấp hơn 1,626 rất nhiều. (c) 0,48 và 0,62. Vẫn dị tốc.
:::

::: solution exr:bio-crab-phase2
(a) Khớp bình phương tối thiểu với 10 cặp logarit cho độ dốc $1.274 \pm 0.024$.

(b) $(1.274 - 1.255)/0.024 = 0.8$, nên phép khớp phù hợp với Huxley. Độ dốc nhỏ hơn nhiều so với $1.626 \pm 0.015$ của cua non, nên sau khi chuyển giai đoạn càng lớn chậm hơn.

(c) $417.6/872.4 = 0.48$ và $1380.0/2235.0 = 0.62$. Tỉ phần vẫn tăng, vì độ dốc vẫn lớn hơn 1. Sự lớn lên vẫn là dị tốc.
:::

::: answer exr:bio-rubner-man
(a) $\qty{2.09}{m^2}$. (b) 101 W. (c) Định luật Kleiber cho 84,1 W, nên quy tắc Rubner cao hơn 20 %.
:::

::: solution exr:bio-rubner-man
(a) $A = 12.3 \times 70^{2/3} = 12.3 \times 16.98 = 209$ đêximét vuông, tức $\qty{2.09}{m^2}$.

(b) Quy tắc ấy là $1000 \times 4184/86400 = \qty{48.4}{W}$ cho mỗi mét vuông. Vậy $P = 2.09 \times 48.4 = \qty{101}{W}$.

(c) Theo @eq:bio-kleiber, $P = \qty{84.1}{W}$. Tỉ số là $101/84.1 = 1.20$. Quy tắc Rubner đến từ chó, nên không chuyển nguyên xi sang người được.
:::

::: answer exr:bio-sphere
(b) 2,54 lần. (c) Chẳng hạn, chân, tay và tai thêm da, còn thân thì dài chứ không tròn.
:::

::: solution exr:bio-sphere
(a) Mỗi đêximét khối nước nặng 1 kg, nên quả cầu có thể tích $V = m$ đêximét khối. Bán kính của nó là $r = (3V/(4\pi))^{1/3}$. Vậy diện tích là $4\pi r^{2} = (36\pi)^{1/3} V^{2/3} = 4.84\, m^{2/3}$ đêximét vuông.

(b) $12.3/4.84 = 2.54$.

(c) Hình cầu có diện tích nhỏ nhất so với thể tích. Người có chân tay, tai và ngón, mỗi thứ thêm da, còn thân thì dài và dẹt chứ không tròn.
:::

::: answer exr:bio-residuals
(a) $-0.006$. (b) 0,019. (c) Có, chỉ lệch chưa tới nửa độ bất định chuẩn. (d) Chỉ có ba nhóm chim, từ 0,15 kg đến 2 kg.
:::

::: solution exr:bio-residuals
(a) Phần dư của gà mái, bồ câu và chim gáy là $-0.057$, $+0.007$ và $+0.031$. Trung bình của chúng là $-0.019/3 = -0.006$.

(b) $s/\sqrt{3} = 0.033/\sqrt{3} = 0.019$.

(c) Trung bình cách không $0.006/0.019 = 0.3$ độ bất định chuẩn. Chim nằm trên đường của thú.

(d) Ba nhóm chim chỉ trải trên 13 lần khối lượng. Một đường riêng cho chim có thể có độ dốc khác mà vẫn đi gần ba điểm này. Phép kiểm tra cần chim trên một khoảng khối lượng rộng.
:::

::: answer exr:bio-local-exponent
(b) $0.864 \pm 0.024$ ở 100 kg và $0.572 \pm 0.022$ ở 10 g. (c) 0,023. (d) 2/3 ở 0,20 kg và 3/4 ở 2,8 kg.
:::

::: solution exr:bio-local-exponent
(a) Đặt $z = \log_{10} m$, khi đó $\log_{10} P = c_0 + c_1 z + c_2 z^{2}$. Số mũ cục bộ là độ dốc trên các trục logarit, $\mathrm{d}(\log_{10} P)/\mathrm{d}z = c_1 + 2 c_2 z$.

(b) Ở 100 kg, $z = 2$ và số mũ là $0.7179 + 4 \times 0.0365 = 0.864$. Phương sai của nó là $u_{c_1}^{2} + 4z^{2} u_{c_2}^{2} + 4z \operatorname{cov}(c_1, c_2) = 5.82 \times 10^{-5} + 4.73 \times 10^{-4} + 5.7 \times 10^{-5}$. Vậy độ bất định là 0,024. Ở 10 g, $z = -2$ và số mũ là 0,572. Số hạng cuối đổi dấu, nên độ bất định là 0,022.

(c) Bỏ qua hiệp phương sai thì cả hai cho $\sqrt{5.82 \times 10^{-5} + 4.73 \times 10^{-4}} = 0.023$. Các ước lượng của $c_1$ và $c_2$ tương quan với nhau, nên sai số của chúng không cộng như các sai số độc lập. Ở đây thay đổi nhỏ, cỡ 5 %.

(d) $c_1 + 2 c_2 z = 2/3$ cho $z = -0.70$, tức $m = \qty{0.20}{kg}$. Giá trị 3/4 cho $z = 0.44$, tức $m = \qty{2.8}{kg}$.
:::

::: answer exr:bio-two-point-error
(a) 0,747. (b) 0,014. (c) Nó phù hợp với $0.738 \pm 0.007$.
:::

::: solution exr:bio-two-point-error
(a) Tỉ số nhiệt lượng là $6421/20.2 = 318$, tỉ số khối lượng là $388/0.173 = 2243$. Số mũ là $\ln 318/\ln 2243 = 0.747$.

(b) Hai điểm chênh nhau $\log_{10} 2243 = 3.35$ theo $X$. Sai số vào khoảng $\sqrt{2} \times 0.033/3.35 = 0.014$.

(c) Hiệu so với phép khớp là 0,009, nhỏ hơn sai số của cặp này. Hai nhóm này cách xa nhau về khối lượng, nên cho số mũ chấp nhận được.
:::

::: answer exr:bio-best-intercept
(c) $S_{XX} = 22.1$, và độ bất định chuẩn của độ dốc là 0,0071.
:::

::: hint exr:bio-best-intercept
(a) Cho đạo hàm của $S$ theo $a$ bằng không. (b) Thay $a$ tốt nhất vào $S$. Viết mỗi phần dư dưới dạng $(Y - \bar Y) - \alpha (X - \bar X)$ rồi khai triển bình phương. (c) Độ bất định là $\sqrt{S_\text{min}/(n - 2)/S_{XX}}$, với $n = 13$.
:::

::: answer exr:bio-network-count
(a) 9. (b) $\beta = 0.577$ và $\gamma = 0.693$. (c) 59 049.
:::

::: solution exr:bio-network-count
(a) $3^{2} = 9$.

(b) $\beta = 3^{-1/2} = 0.577$ và $\gamma = 3^{-1/3} = 0.693$.

(c) $N_\mathrm{c} = 3^{10} = 59\,049$.

(d) Cấp $k$ có $3^{k}$ ống bán kính $\beta^{k} r_0$. Tổng tiết diện của chúng là $3^{k} \pi \beta^{2k} r_0^{2} = (3\beta^{2})^{k} \pi r_0^{2} = \pi r_0^{2}$, vì $3\beta^{2} = 1$.
:::

::: answer exr:bio-elastic
(b) 256. (d) 6,35.
:::

::: solution exr:bio-elastic
(a) $8^{2/3} = 4$, nên tỉ số chiều dài bằng tỉ số đường kính lũy thừa 2/3.

(b) Khối lượng tăng theo $l d^{2}$, nên tỉ số là $4 \times 8^{2} = 256$.

(c) $256^{3/8} = 8$ và $256^{1/4} = 4$. Cả hai đều khớp.

(d) Với cùng hình dạng, mỗi độ dài tăng theo $m^{1/3}$: $256^{1/3} = 6.35$. Cột đồng dạng đàn hồi thì ngắn hơn và dày hơn thế.
:::

::: answer exr:bio-network-volume
(b) 4,85 với $n = 2$.
:::

::: hint exr:bio-network-volume
(a) Dùng $r_k = \beta^{k} r_0$ và $l_k = \gamma^{k} l_0$, rồi tính $n \beta^{2} \gamma$. (b) Tổng là một cấp số nhân với công bội $n^{-1/3}$. (c) Viết $r_0 = r_N \beta^{-N}$ và $l_0 = l_N \gamma^{-N}$, rồi dùng $N_\mathrm{c} = n^{N}$.
:::

::: answer exr:bio-mouse-food
Khoảng 3 g thức ăn khô mỗi ngày, tức 16 % khối lượng của nó.
:::

::: solution exr:bio-mouse-food
Lúc nghỉ, $P = 3.475 \times 0.020^{3/4} = \qty{0.185}{W}$. Công suất trung bình gấp ba lần thế, tức \qty{0.554}{W}. Trong một ngày, đó là $0.554 \times 86400 = \qty{47.9}{kJ}$, nên lượng thức ăn là $47.9/15 = \qty{3.2}{g}$. Tức là 16 % trong 20 g của con chuột. Chuột chù ở @ex:bio-shrew-elephant ăn một tỉ phần lớn hơn nhiều, vì nó nhỏ hơn và côn trùng của nó thì ướt. Kết quả chỉ tốt đến mức hệ số 3 và năng lượng của thức ăn cho phép.
:::

::: answer exr:bio-human-beats
(a) $2.95 \times 10^{9}$. (b) 69 lần mỗi phút. (c) Gấp 2,2 lần trung vị. (d) Khoảng 37 năm.
:::

::: solution exr:bio-human-beats
(a) Một năm có $5.26 \times 10^{5}$ phút. Vậy $N_\mathrm{b} = 70 \times 80 \times 5.26 \times 10^{5} = 2.95 \times 10^{9}$.

(b) Theo @eq:bio-heart, $f = 217 \times 70^{-0.27} = \qty{68.9}{min^{-1}}$, gần với 70 của người ấy.

(c) $2.95 \times 10^{9}/(1.35 \times 10^{9}) = 2.2$.

(d) $1.35 \times 10^{9}/(70 \times 5.26 \times 10^{5}) = 37$ năm.
:::
