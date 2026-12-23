---
title: Đối chiếu công thức với số liệu năm 1913
source: content/Q1-modern-physics/06-nucleus/05-rth-data.md
source_hash: "d5002b6a"
translator: agent
reviewed_by: ""
---

Mục 4 khép lại bằng một công thức đưa ra ba dự đoán: số đếm giảm theo $1/\sin^4(\theta/2)$, tăng theo $Z^2$ và giảm theo $1/K^2$. Công thức chỉ đáng tin khi số đếm xác nhận nó. Năm 1913, Geiger và Marsden lần lượt kiểm tra từng thừa số của @eq:rth-rutherford, thêm bề dày lá kim loại làm phép thử thứ tư [@geiger1913]. Mục này xem xét bảy bảng số liệu của họ và đánh giá mỗi thừa số đứng vững đến đâu.

## Thí nghiệm

Số đếm năm 1909 đến từ những tấm kim loại dày, hắt hạt trở lại ở nhiều độ sâu khác nhau. Muốn kiểm tra công thức thì cần lá mỏng, chùm tia hẹp và màn đặt ở góc đã biết.

::: experiment xp:rth-gm1913 (Geiger và Marsden kiểm tra công thức, 1913)
Nguồn R chứa khí phóng xạ của radi hoặc radi C được đặt trong một ống, @fig:rth-opening. Khe D cho một chùm hẹp hạt alpha rơi lên lá kim loại F, cách đó khoảng $\qty{2.5}{cm}$. Hộp B mang kính hiển vi M và màn kẽm sunfua S, quay quanh lá kim loại nhờ một khớp mài. Nhờ vậy màn nhìn lá từ mọi góc giữa $5°$ và $150°$, ở khoảng cách chừng $\qty{1.6}{cm}$. Hộp được hút chân không để không khí không làm chậm hay làm lệch hạt. Người quan sát đếm các chớp sáng qua kính hiển vi. Trong toàn bộ công trình, họ đã đếm hơn 100 000 chớp sáng [@geiger1913]. Nguồn phân rã dần trong mỗi lượt đo, nên mọi số đếm được quy về cùng một cường độ nguồn. Số đếm khi không có lá kim loại, vài chớp mỗi phút, được trừ đi. Bảy bảng này là bộ dữ liệu `data/Q1/geiger-marsden1913`.
:::

Các bảng cho số đếm mỗi phút sau những hiệu chỉnh này, không phải số đếm thô. Số đếm $N$ chớp sáng có độ bất định cỡ $\sqrt{N}$, nên số đếm 100 bất định khoảng 10 phần trăm. Các số đếm trong cùng một bảng dùng chung nguồn và lá kim loại, nên tỉ số giữa chúng không phụ thuộc vào cả hai.

## Góc

Số đếm có theo đúng dạng của định luật không? Với năng lượng và lá kim loại cố định, @eq:rth-detector và @eq:rth-rutherford cho $N \propto 1/\sin^4(\theta/2)$, nên tích $N\sin^4(\theta/2)$ phải như nhau ở mọi góc. Bảng II của bài báo cho tích này với một lá vàng và một lá bạc ở mười một góc, từ $15°$ đến $150°$.

::: lab lab:rth-gm1913-angle (Kiểm tra định luật góc bằng số đếm năm 1913) {kind=data data=geiger-marsden1913}
*Mục tiêu.* Tìm số mũ $p$ trong $N \propto 1/\sin^p(\theta/2)$ từ số đếm của Geiger và Marsden, rồi so với số mũ 4 trong @eq:rth-rutherford.

*Dữ liệu.* Tệp `data/Q1/geiger-marsden1913/extract/table2-angle.csv` cho số đếm mỗi phút của loạt đo thứ nhất trong Bảng II, sau các hiệu chỉnh nêu ở @xp:rth-gm1913 [@geiger1913]. Lá vàng có tương đương không khí $\qty{0.3}{cm}$, tức dày khoảng $\qty{0.6}{\micro m}$.

| $\theta$ | $150°$ | $135°$ | $120°$ | $105°$ | $75°$ | $60°$ | $45°$ | $37{,}5°$ | $30°$ | $22{,}5°$ | $15°$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1/\sin^4(\theta/2)$ | 1,15 | 1,38 | 1,79 | 2,53 | 7,25 | 16,0 | 46,6 | 93,7 | 223 | 690 | 3445 |
| Vàng $N$ | 33,1 | 43,0 | 51,9 | 69,5 | 211 | 477 | 1435 | 3300 | 7800 | 27 300 | 132 000 |
| Vàng $N\sin^4(\theta/2)$ | 28,8 | 31,2 | 29,0 | 27,5 | 29,1 | 29,8 | 30,8 | 35,3 | 35,0 | 39,6 | 38,4 |

Các hàng $1/\sin^4(\theta/2)$ và $N\sin^4(\theta/2)$ được chép đúng như in trong bài báo. Người đọc tự tính sẽ được giá trị khác ở vài cột, chẳng hạn 1,37; 1,78; 2,52 và 7,28 ở $135°$, $120°$, $105°$ và $75°$.

*Phân tích.*

1. Lấy logarit của định luật: $\ln N = c + p\ln\left(1/\sin(\theta/2)\right)$. Trên hệ trục này, định luật là một đường thẳng có hệ số góc $p$.
2. Khớp đường thẳng với mười một điểm bằng phương pháp bình phương tối thiểu (math3:P2, Chương 10). Tìm $p$, sai số chuẩn của nó, và độ tản mạn $s$ của các điểm quanh đường thẳng.
3. Lặp lại phép khớp, chỉ với bảy điểm từ $45°$ đến $150°$.
4. Làm tương tự với lá bạc, có số đếm nằm trong cùng tệp.

*Kết quả.* Số đếm của vàng giảm 3988 lần, từ 132 000 ở $15°$ xuống 33,1 ở $150°$. Khớp cả mười một điểm cho $p = 4{,}163 \pm 0{,}027$, với $s = 0{,}058$, @fig:rth-gm1913-angle. Bảy điểm từ $45°$ trở lên cho $p = 4{,}039 \pm 0{,}053$, cách 4 chưa tới một sai số chuẩn. Với bạc, hai phép khớp cho $4{,}229 \pm 0{,}046$ và $4{,}089 \pm 0{,}048$. Ở các góc lớn, số mũ của định luật được nghiệm đúng tới khoảng 1 phần trăm.

*Những điểm cần nghi ngờ.* Với vàng, tích $N\sin^4(\theta/2)$ nằm giữa 27,5 và 31,2 từ $45°$ đến $150°$, nhưng tăng lên 39,6 ở $22{,}5°$. Sự tăng này không phải tản mạn ngẫu nhiên, và nó kéo số mũ của phép khớp toàn bộ lên trên 4. Ở góc nhỏ, chùm hạt không còn hẹp so với góc đo. Tại đó các tác giả đã hiệu chỉnh số đếm tới 20 phần trăm vì bề rộng của chùm, và chính hiệu chỉnh này cũng bất định. Loạt đo thứ hai dùng lá vàng mỏng hơn và chùm hẹp hơn, xuống tới tận $5°$. Loạt này cho $p = 3{,}91 \pm 0{,}05$ từ $5°$ đến $30°$, thấp hơn 4. Ghép hai loạt đo ở ba góc chung thì số đếm thay đổi khoảng 280 000 lần từ $5°$ đến $150°$; công thức cho 240 000 lần.
:::

::: figure fig:rth-gm1913-angle {fig=q1-06-gm1913-angle width=1}
Số đếm của Geiger và Marsden (1913) với vàng (chấm đặc) và bạc (vòng tròn rỗng), Bảng II, loạt đo thứ nhất [@geiger1913]. (a) Số đếm theo $1/\sin^4(\theta/2)$ trên trục logarit; các đường thẳng có hệ số góc 1 như @eq:rth-rutherford. (b) $N\sin^4(\theta/2)$ chia cho giá trị trung bình của nó từ $45°$ đến $150°$. Phần tăng ở góc nhỏ nằm đúng chỗ các tác giả hiệu chỉnh nhiều nhất cho bề rộng của chùm.
:::

Định luật góc đúng trên một khoảng mà số đếm thay đổi chừng 280 000 lần, với một tham số tự do duy nhất là hệ số tỉ lệ chung. Nguyên tử Thomson cho tỉ lệ hạt giảm theo $\exp(-\theta^2/\theta_0^2)$, @eq:rth-rayleigh, và không hàm mũ nào bám theo được những điểm này.

## Bề dày, khối lượng nguyên tử và tốc độ

Phép thử góc kiểm tra dạng của định luật. Ba phép thử nữa kiểm tra các thừa số đứng trước nó: số hạt nhân $nt$, điện tích $Z$ và năng lượng $K$.

Theo @eq:rth-detector, số đếm phải tăng tỉ lệ với bề dày $t$ của lá, chừng nào mỗi hạt bị nhiều nhất một hạt nhân làm lệch. Bảng III cho số đếm ở một góc với từ một đến chín lá vàng, @fig:rth-gm1913-tests a. Bề dày được tính bằng xentimét tương đương không khí, tức bề dày lớp không khí làm chậm hạt đúng bằng lá ấy. Với vàng, $\qty{1}{cm}$ không khí ứng với khoảng $\qty{2.1}{\micro m}$. Một đường thẳng qua gốc toạ độ khớp với năm điểm, có hệ số góc 158,3 số đếm mỗi phút trên mỗi xentimét không khí. Phần dư lớn nhất là $-6{,}7$ ở tám lá, khoảng 5 phần trăm số đếm. Đường thẳng có tung độ gốc tự do cho $5{,}5 \pm 3{,}7$ ở bề dày bằng không, cách không trong vòng 1,5 sai số chuẩn. Vậy số đếm tăng tỉ lệ với bề dày, từ $\qty{0.23}{\micro m}$ đến $\qty{1.9}{\micro m}$ vàng.

Số đếm phải tăng theo $Z^2$, bình phương điện tích hạt nhân. Năm 1913 người ta chưa biết điện tích này, nên các tác giả kiểm tra phỏng đoán của Rutherford rằng nó tỉ lệ với $A$. Họ so sánh các lá có cùng tương đương không khí. Theo một quy tắc thời đó, mỗi nguyên tử làm chậm hạt alpha tỉ lệ với $\sqrt{A}$. Vậy lá có cùng tương đương không khí chứa số nguyên tử tỉ lệ với $1/\sqrt{A}$. Khi đó số đếm biến thiên như $A^2/\sqrt{A} = A^{3/2}$. Bảng VI cho số đếm với sáu kim loại và với cacbon dưới dạng sáp parafin, @fig:rth-gm1913-tests b. Khớp $\ln N$ theo $\ln A$ cho hệ số góc $1{,}386 \pm 0{,}035$, gần giá trị dự đoán 1,5. Riêng sáu kim loại cho $1{,}43 \pm 0{,}05$. Vậy số đếm tính trên mỗi nguyên tử tăng xấp xỉ như $A^{1{,}9}$, gần với $A^2$, và điện tích hạt nhân tăng xấp xỉ như $A$.

Số đếm phải giảm theo $1/K^2$, tức theo $1/v^4$. Các tác giả làm chậm hạt bằng những tấm mica, rồi suy ra tốc độ từ quãng chạy còn lại trong không khí. Bảng VII cho số đếm ở bảy tốc độ, từ khi không có mica đến khi có sáu tấm, @fig:rth-gm1913-tests c. Trong khoảng này $1/v^4$ thay đổi 9,22 lần, còn số đếm thay đổi 10,3 lần. Khớp $\ln N$ theo $\ln(1/v^4)$ cho hệ số góc $1{,}062 \pm 0{,}046$, so với giá trị dự đoán 1. Tích $Nv^4$, theo đơn vị của bảng, nằm giữa 22,3 và 28,5.

::: figure fig:rth-gm1913-tests {fig=q1-06-gm1913-tests width=1}
Ba phép thử còn lại của Geiger và Marsden (1913) [@geiger1913]. (a) Các lá vàng ở $25°$: số đếm theo bề dày, cùng đường thẳng qua gốc toạ độ (Bảng III). (b) Các lá có cùng tương đương không khí $\qty{0.6}{cm}$: số đếm theo khối lượng nguyên tử, cùng đường thẳng hệ số góc $3/2$ (Bảng VI). (c) Hạt bị mica làm chậm: số đếm theo $1/v^4$, tính tương đối so với tốc độ khi không có mica, cùng đường thẳng hệ số góc 1 (Bảng VII).
:::

## Điện tích hạt nhân

Các phép thử trên dùng tỉ số, nên không cần biết cường độ nguồn. Để tìm chính $Z$, các tác giả còn đo số hạt trong chùm. Họ đếm trực tiếp các chớp sáng do nguồn gây ra, hoặc suy ra số hạt từ tia gamma của nguồn. Màn chỉ ghi được khoảng 85 phần trăm số hạt, và số đếm đã được hiệu chỉnh cho điều này.

::: example ex:rth-gm-charge (Điện tích của vàng từ một số đếm)
Lá vàng tương đương không khí $\qty{0.1}{cm}$, dày $\qty{2.1e-7}{m}$, làm lệch một tỉ lệ $3{,}7 \times 10^{-7}$ số hạt alpha của radi C tới màn diện tích $\qty{1}{mm^2}$. Màn đặt cách lá $\qty{1}{cm}$, ở góc $45°$ [@geiger1913]. Các tác giả lấy tốc độ hạt là $\qty{2.06e7}{m/s}$. Tìm $Z$.

*Lời giải.* Màn nhìn lá dưới góc khối $\Delta\Omega = \qty{1e-6}{m^2}/(\qty{0.01}{m})^2 = \qty{0.01}{sr}$. Theo @eq:rth-number-density, $nt = \qty{5.907e28}{m^{-3}} \times \qty{2.1e-7}{m} = \qty{1.2405e22}{m^{-2}}$. Theo @eq:rth-detector,
$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{3.7 \times 10^{-7}}{nt\,\Delta\Omega} = \qty{2.983e-27}{m^2/sr} = \qty{29.8}{b/sr}.
$$
Với $\sin^4 22{,}5° = 0{,}021447$, @eq:rth-rutherford cho $(d/4)^2 = \qty{0.6397}{b}$, nên $d = \qty{32.0}{fm}$. Từ tốc độ suy ra $K = mv^2/2 = \qty{8.80}{MeV}$. Với $d = 2Ze^2/(4\pi\varepsilon_0K)$ và $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$, ta được $Z = dK/(2 \times \qty{1.440}{MeV.fm}) = 97{,}7$. Các tác giả viết rằng điện tích vào khoảng một nửa khối lượng nguyên tử, tức 98,5, và có lẽ chính xác tới 20 phần trăm. Theo các bảng số liệu ngày nay, hạt alpha của radi C có năng lượng $\qty{7.69}{MeV}$ chứ không phải $\qty{8.80}{MeV}$. Với năng lượng này, cùng số đếm ấy cho $Z = 85$, cao hơn 79 khoảng 8 phần trăm.
:::

Cũng trong năm ấy, phỏng đoán của Rutherford rằng $Z$ vào khoảng $A/2$ nhường chỗ cho số hiệu nguyên tử. Các vạch tia X của Moseley xếp các nguyên tố thành một dãy theo một số nguyên $Z$, @sec:xry-moseley. Số này được coi là điện tích hạt nhân. Năm 1920, James Chadwick đo trực tiếp điện tích này bằng hạt alpha và các lá bạch kim, bạc và đồng [@chadwick1920]. Ông tìm được $77{,}4 \pm 1{,}0$, $46{,}3 \pm 1{,}0$ và $29{,}3 \pm 0{,}5$, trong khi số hiệu nguyên tử của ba nguyên tố này là 78, 47 và 29. Vậy điện tích hạt nhân chính là số hiệu nguyên tử, với sai lệch khoảng 1 phần trăm.

::: check chk:rth-data
1. Vì sao phép thử định luật góc không cần biết số hạt trong chùm?
2. Lá có cùng tương đương không khí chứa ít nguyên tử của nguyên tố nặng hơn so với nguyên tố nhẹ. Vì sao?
3. Số đếm năm 1913 ở $150°$ là 33,1 mỗi phút. Phải đếm trong bao lâu để biết số này với độ chính xác 5 phần trăm?
:::
