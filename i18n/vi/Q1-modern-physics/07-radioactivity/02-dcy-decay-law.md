---
title: Định luật phóng xạ
source: content/Q1-modern-physics/07-radioactivity/02-dcy-decay-law.md
source_hash: "7aec75c8"
translator: agent
reviewed_by: ""
---

Năm 1900, Rutherford thổi một chất khí từ muối thori vào một buồng đo và đo dòng điện chạy qua không khí nhờ các tia của khí ấy [@rutherford1900]. Dòng điện giảm còn một nửa sau khoảng một phút, còn một phần tư sau khoảng hai phút, và cứ thế tiếp tục. Dù lượng khí ban đầu là bao nhiêu, thời gian để giảm một nửa vẫn như cũ. Vì sao một khoảng thời gian cố định lại làm mọi lượng giảm một nửa? Mục này tìm câu trả lời trong một giả thiết duy nhất về từng hạt nhân, rồi kiểm tra định luật suy ra từ đó bằng các số đo của Rutherford.

## Xác suất không đổi

Giả sử mọi hạt nhân cùng loại đều có cùng xác suất phân rã trong mỗi khoảng thời gian ngắn $\mathrm{d}t$, cụ thể là $\lambda\,\mathrm{d}t$. Xác suất này không phụ thuộc vào việc hạt nhân đã tồn tại bao lâu, cũng không phụ thuộc vào các hạt nhân khác. Nó cũng không phụ thuộc vào nhiệt độ hay môi trường hoá học xung quanh. Hằng số $\lambda$ là **hằng số phóng xạ**, có đơn vị $\mathrm{s^{-1}}$.

Một trò chơi xúc xắc cho thấy giả thiết này dẫn tới điều gì. Gieo 1000 con xúc xắc, bỏ ra mọi con hiện mặt sáu, rồi gieo lại những con còn lại. Ở mỗi lần gieo, mỗi con xúc xắc có xác suất $1/6$ bị loại, dù nó đã qua được bao nhiêu lần gieo. @fig:dcy-dice cho thấy một ván chơi mô phỏng. Số xúc xắc còn lại giảm khoảng một phần sáu sau mỗi lần gieo, nên sau $n$ lần gieo còn $1000 \times (5/6)^n$ con. Số này giảm một nửa sau $\ln 2/\ln(6/5) = 3{,}80$ lần gieo, bất kể lúc đầu có bao nhiêu con.

::: figure fig:dcy-dice {fig=q1-07-dice width=1}
Ván chơi mô phỏng với 1000 con xúc xắc, trong đó sau mỗi lần gieo, mọi con hiện mặt sáu đều bị bỏ ra. Các chấm là một ván do máy tính chơi với hạt giống cố định, không phải gieo thật. Đường cong là số con còn lại kì vọng, $1000 \times (5/6)^n$; nó giảm một nửa sau mỗi 3,80 lần gieo.
:::

Cách đếm tương tự cho các hạt nhân dẫn tới định luật phóng xạ. Trong $N$ hạt nhân, trung bình có $\lambda N\,\mathrm{d}t$ hạt phân rã trong thời gian $\mathrm{d}t$.

::: law law:dcy-constant-chance (Xác suất phân rã không đổi) {evidence=xp:dcy-thoron lean="none: an empirical law about nuclei; the theorem that follows from it is a target of the Lean list of Q1"}
Mỗi hạt nhân thuộc một loại và một trạng thái cho trước phân rã trong khoảng thời gian ngắn $\mathrm{d}t$ với xác suất $\lambda\,\mathrm{d}t$. Hằng số $\lambda$ như nhau với mọi hạt nhân thuộc loại đó. Xác suất này không phụ thuộc vào tuổi của hạt nhân, vào các hạt nhân khác, hay vào nhiệt độ, áp suất và liên kết hoá học. Liên kết hoá học làm $\lambda$ thay đổi chưa tới khoảng 1 phần trăm, và chỉ với những hạt nhân phân rã bằng cách bắt một electron của chính nguyên tử mình.
:::

::: derivation der:dcy-decay-law (Định luật phóng xạ suy ra từ xác suất không đổi)
Gọi $N(t)$ là số hạt nhân ở thời điểm $t$. Trong thời gian $\mathrm{d}t$, số này giảm đi đúng bằng số hạt phân rã, trung bình là $\lambda N\,\mathrm{d}t$, nên

$$
\frac{\mathrm{d}N}{\mathrm{d}t} = -\lambda N.
$$ {#eq:dcy-rate}

Chia cho $N$ rồi lấy tích phân từ $0$ đến $t$: $\ln N(t) - \ln N_0 = -\lambda t$, với $N_0 = N(0)$. Vậy $N(t) = N_0 e^{-\lambda t}$. Cách thứ hai cho cùng kết quả đối với một hạt nhân. Chia thời gian $t$ thành $n$ bước ngắn, mỗi bước dài $t/n$. Hạt nhân sống sót qua mỗi bước với xác suất $1 - \lambda t/n$, và các bước độc lập với nhau, nên nó sống sót qua tất cả các bước với xác suất $(1 - \lambda t/n)^n$. Khi $n$ tăng, biểu thức này tiến tới $e^{-\lambda t}$. Trong $N_0$ hạt nhân, trung bình có $N_0 e^{-\lambda t}$ hạt sống sót.
:::

::: theorem thm:dcy-decay-law (Định luật phóng xạ) {lean="none: that the exponential solves dN/dt = -λN and is its only solution with N(0) = N0 is a target of the Lean list of Q1 that is not written yet"}
Nếu mỗi hạt nhân phân rã với xác suất không đổi $\lambda\,\mathrm{d}t$ trong mỗi khoảng thời gian $\mathrm{d}t$, thì hạt nhân sống sót tới thời điểm $t$ với xác suất $e^{-\lambda t}$. Với $N_0$ hạt nhân lúc $t = 0$, số hạt nhân kì vọng còn lại ở thời điểm $t$ là
$$
N(t) = N_0 e^{-\lambda t}.
$$ {#eq:dcy-decay-law}
Đây là nghiệm duy nhất của @eq:dcy-rate thoả mãn $N(0) = N_0$.
:::

Đó là **định luật phóng xạ**. Định luật này áp dụng cho số hạt nhân kì vọng. Số hạt nhân thực tế dao động quanh giá trị ấy, cỡ $\sqrt{N}$, như @sec:dcy-poisson sẽ chỉ ra. Vì vậy với mẫu gồm $10^{20}$ hạt nhân, định luật chính xác tới cỡ một phần $10^{10}$. Với mẫu chỉ gồm mười hạt nhân, nó chỉ cho một hình dung gần đúng.

## Chu kì bán rã và thời gian sống trung bình

Hạt nhân sống được bao lâu? Định luật phóng xạ trả lời bằng hai khoảng thời gian, @fig:dcy-decay-curve. **Chu kì bán rã** $t_{1/2}$ là thời gian để một nửa số hạt nhân phân rã. Đặt $e^{-\lambda t_{1/2}} = 1/2$:

$$
t_{1/2} = \frac{\ln 2}{\lambda}.
$$ {#eq:dcy-half-life}

Sau hai chu kì bán rã còn lại một phần tư, và sau mười chu kì bán rã còn khoảng một phần nghìn, $2^{-10} = 1/1024$. **Thời gian sống trung bình** $\tau$ là thời gian trung bình mà một hạt nhân tồn tại. Hạt nhân phân rã trong khoảng từ $t$ đến $t + \mathrm{d}t$ với xác suất $e^{-\lambda t}\lambda\,\mathrm{d}t$, tức xác suất sống sót tới $t$ nhân với xác suất phân rã ngay lúc đó. Vậy

$$
\tau = \int_0^\infty t\,\lambda e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda} = \frac{t_{1/2}}{\ln 2}.
$$ {#eq:dcy-mean-life}

Thời gian sống trung bình dài hơn chu kì bán rã $1/\ln 2 = 1{,}443$ lần. Sau một thời gian sống trung bình, số hạt nhân giảm đi $e$ lần. Radon 222 có $t_{1/2} = \qty{3.8215}{d}$ [@kondev2021], nên $\tau = \qty{5.513}{d}$.

Định luật này không có trí nhớ. Hạt nhân đã sống được thời gian $t$ sẽ sống thêm được thời gian $s$ với xác suất $e^{-\lambda(t + s)}/e^{-\lambda t} = e^{-\lambda s}$. Đó đúng là xác suất của một hạt nhân mới. Vậy hạt nhân không già đi, và chu kì bán rã vẫn như nhau dù bạn bắt đầu bấm giờ vào lúc nào.

::: figure fig:dcy-decay-curve {fig=q1-07-decay-curve width=1}
Định luật phóng xạ theo thời gian tính bằng số chu kì bán rã. (a) Trên các trục tuyến tính, mỗi chu kì bán rã làm phần còn lại giảm một nửa. (b) Trên trục lôgarit, định luật là một đường thẳng có hệ số góc $-\lambda$. Phần còn lại giảm tới $1/e$ ở thời điểm bằng thời gian sống trung bình $\tau$.
:::

## Độ phóng xạ

Máy dò không thấy các hạt nhân còn lại; nó thấy các phân rã. Số phân rã trong một đơn vị thời gian là **độ phóng xạ**,

$$
A = -\frac{\mathrm{d}N}{\mathrm{d}t} = \lambda N = A_0 e^{-\lambda t}.
$$ {#eq:dcy-activity}

Độ phóng xạ giảm với cùng chu kì bán rã như số hạt nhân. Đơn vị SI của nó là becquerel, $\qty{1}{Bq}$, tức một phân rã mỗi giây. Đơn vị cũ là curi, bằng $\qty{3.7e10}{Bq}$, gần bằng độ phóng xạ của một gam radi.

::: example ex:dcy-radium-gram (Độ phóng xạ của một gam radi)
Tìm độ phóng xạ của $\qty{1.000}{g}$ radi 226. Chu kì bán rã của nó là $\qty{1600}{yr}$ [@kondev2021], với $\qty{1}{yr} = \qty{3.1557e7}{s}$, và khối lượng mol là $\qty{226.025}{g/mol}$.

Số hạt nhân là $N = (\qty{1.000}{g}/\qty{226.025}{g/mol}) \times \qty{6.02214e23}{mol^{-1}} = 2{,}6644 \times 10^{21}$. Hằng số phóng xạ là $\lambda = \ln 2/(1600 \times \qty{3.1557e7}{s}) = \qty{1.3728e-11}{s^{-1}}$. Vậy $A = \lambda N = \qty{3.658e10}{Bq}$, tức 0,989 curi. Mỗi giây, một gam radi có 37 tỉ phân rã, vậy mà mỗi năm nó chỉ mất một nguyên tử trong 2300.
:::

::: example ex:dcy-iodine (Bao lâu thì còn 1 phần trăm?)
Một bệnh nhân dùng iot 131 để chữa bệnh tuyến giáp. Chu kì bán rã của iot 131 là $\qty{8.0249}{d}$ [@kondev2021]. Mất bao lâu để độ phóng xạ của nó giảm còn 1 phần trăm, nếu cơ thể không thải ra chút nào?

Độ phóng xạ giảm còn $A_0/100$ khi $e^{-\lambda t} = 1/100$, nên $t = \ln 100/\lambda = t_{1/2} \times \ln 100/\ln 2 = \qty{8.0249}{d} \times 6{,}644 = \qty{53.3}{d}$. Đó là 6,6 chu kì bán rã, nằm giữa sáu lần giảm một nửa, $1/64$, và bảy lần, $1/128$. Cơ thể cũng thải iot ra ngoài, nên độ phóng xạ trong cơ thể giảm nhanh hơn.
:::

## Thoron của Rutherford

Chất khí thật có tuân theo định luật này không? Các số đo năm 1900 của Rutherford cho phép kiểm tra điều đó, với chất khí ngày nay gọi là radon 220.

::: experiment xp:dcy-thoron (Sự phân rã của khí phóng xạ thori, 1900)
Rutherford cho một dòng không khí chậm thổi qua thori oxit vào một buồng kim loại, và không khí mang khí phóng xạ theo [@rutherford1900]. Sau đó ông ngừng dòng khí và đóng buồng lại. Một hiệu điện thế đặt giữa hai đầu buồng kéo các ion mà tia phóng xạ tạo ra trong không khí, và một điện kế đo dòng điện. Dòng điện là thước đo độ phóng xạ của chất khí. Bảng III của bài báo cho dòng điện $I$ ở tám thời điểm $t$, tính theo giá trị đầu tiên:

| $t$ (s) | 0 | 28 | 62 | 118 | 155 | 210 | 272 | 360 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I$ | 1 | 0,69 | 0,51 | 0,23 | 0,14 | 0,067 | 0,041 | 0,018 |

Rutherford viết rằng dòng điện giảm còn một nửa sau khoảng một phút.
:::

Nếu @eq:dcy-activity đúng thì $\ln I = \ln I_0 - \lambda t$, một đường thẳng. Phép khớp bình phương tối thiểu $\ln I$ theo $t$ coi mọi số đo có cùng độ bất định tương đối. Phép khớp cho hệ số góc $-\lambda = \qty{-0.01145}{s^{-1}}$ với độ bất định chuẩn $\qty{0.00042}{s^{-1}}$, tính từ độ tản mạn của tám điểm quanh đường thẳng, @fig:dcy-thoron-fit. Độ tản mạn quanh đường thẳng là 0,14 theo $\ln I$, tức 14 phần trăm theo $I$. Con số này lớn hơn nhiều so với sai số làm tròn trong bảng, nên nó đến từ phép đo. Bộ dữ liệu `rutherford1900-thoron` chứa bảng này.

::: example ex:dcy-thoron-half (Chu kì bán rã của thoron từ số liệu năm 1900)
Tìm chu kì bán rã và độ bất định của nó từ $\lambda = \qty{0.011446}{s^{-1}}$ với $u(\lambda) = \qty{0.000422}{s^{-1}}$.

Theo @eq:dcy-half-life, $t_{1/2} = 0{,}693147/\qty{0.011446}{s^{-1}} = \qty{60.56}{s}$. Độ bất định tương đối của $\lambda$ cho cùng độ bất định tương đối của $t_{1/2}$, ở đây là $0{,}000422/0{,}011446 = 3{,}7$ phần trăm, nên $u(t_{1/2}) = \qty{2.2}{s}$. Chất khí của Rutherford có $t_{1/2} = \qty{60.6(22)}{s}$, và thời gian sống trung bình là $\qty{87}{s}$.
:::

::: figure fig:dcy-thoron-fit {fig=q1-07-thoron-fit width=1}
Các số đo thoron năm 1900 của Rutherford [@rutherford1900]. (a) Dòng điện trên trục lôgarit, cùng đường khớp, $t_{1/2} = \qty{60.6}{s}$, và đường ứng với chu kì bán rã ngày nay, $\qty{55.6}{s}$ [@kondev2021]. (b) Phần dư của $\ln I$ so với đường khớp.
:::

Các điểm nằm sát một đường thẳng trong khi dòng điện thay đổi 55 lần, nên trong giới hạn độ tản mạn, sự phân rã đúng là theo hàm mũ. Chu kì bán rã ngày nay của radon 220 là $\qty{55.6(1)}{s}$ [@kondev2021]. Giá trị của Rutherford dài hơn $\qty{5.0}{s}$, bằng 2,2 lần độ bất định chuẩn của nó. Vậy giá trị ấy hơi dài, nhưng không vượt quá nhiều so với mức mà sự ngẫu nhiên cho phép. Cũng có thể có một nguyên nhân nằm ở thiết bị. Khí phóng xạ để lại trên thành buồng một lớp cặn phóng xạ, và lớp cặn này tự nó phân rã trong vài giờ. Dòng điện gần như không đổi của lớp cặn sẽ nâng các số đo cuối lên, ở đó dòng điện của chất khí đã nhỏ. Quả thật phần dư cuối cùng là lớn nhất, và @exr:dcy-thoron-offset kiểm tra ý tưởng này.

::: check chk:dcy-decay-law
1. Một mẫu có chu kì bán rã $\qty{10}{min}$. Sau $\qty{30}{min}$ còn lại bao nhiêu phần của mẫu, và thời gian sống trung bình của nó là bao nhiêu?
2. Trong trò chơi xúc xắc, xác suất bị loại ở mỗi lần gieo là $1/6 = 0{,}167$, nhưng số con còn lại giảm theo $e^{-0{,}182n}$. Vì sao hai con số này khác nhau, và khi nào chúng gần bằng nhau?
3. Một hạt nhân radon 222 đã tồn tại được 30 ngày. Xác suất để nó tồn tại thêm 3,8 ngày nữa là bao nhiêu?
:::
