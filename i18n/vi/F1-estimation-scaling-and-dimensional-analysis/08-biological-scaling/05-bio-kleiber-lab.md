---
title: "Thực hành: khớp dữ liệu của Kleiber"
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/05-bio-kleiber-lab.md
source_hash: "5482f6c2"
translator: agent:f1
reviewed_by: ""
---

Kleiber không có máy tính. Ông chia cho $m^{3/4}$ và thấy các con số ra gần bằng nhau. Với bảng của ông và một bảng tính, bạn có thể hỏi thêm. Số mũ nào khớp tốt nhất, nó được biết chắc đến đâu, và 2/3 có khớp tốt bằng không?

::: lab lab:bio-kleiber-fit (Khớp dữ liệu của Kleiber) {kind=data data=kleiber-1932}
*Mục tiêu.* Khớp một luật lũy thừa với 13 nhóm trong bảng năm 1932 của Kleiber. Cho số mũ kèm độ bất định chuẩn, rồi kiểm tra các số mũ 2/3 và 3/4 bằng phần dư của chúng.

*Dữ liệu.* Tệp `data/F1/kleiber-1932/extract/table1.csv` có một hàng cho mỗi nhóm trong Bảng 1 của Kleiber [@kleiber1932]. Nó cho tên con vật, là thú hay chim, khối lượng trung bình tính bằng kilôgam và nhiệt tính bằng kilôcalo mỗi ngày. Bài báo được mở cho mọi người đọc.

*Phương pháp.* (1) Đổi mỗi nhiệt lượng sang oát: nhân với \qty{4184}{J} rồi chia cho \qty{86400}{s}. (2) Tính $X = \log_{10}(m/\text{kg})$ và $Y = \log_{10}(P/\text{W})$ cho mỗi nhóm. (3) Khớp đường thẳng $Y = a + \alpha X$ bằng bình phương tối thiểu như ở Chương 4, kèm độ bất định chuẩn của độ dốc. (4) Tìm phần dư $Y - a - \alpha X$ của mỗi nhóm và vẽ nó theo $X$. (5) Cố định độ dốc ở 2/3 và tìm $a$ tốt nhất, chính là trung bình của $Y - 2X/3$. Tìm tổng $S$ của bình phương các phần dư. Làm tương tự với 3/4. (6) Tìm số mũ chỉ từ hai nhóm, với vài cặp khác nhau.

*Phân tích.* Kết quả của từng bước có ở dưới đây. Hãy so chúng với kết quả của bạn.
:::

## Phép khớp

Phép khớp với 13 nhóm cho
$$ \alpha = 0.738 \pm 0.007 , \qquad a = 0.552 \pm 0.012 . $$ {#eq:bio-lab-fit}
Vậy đường thẳng đi qua 3,56 W ở 1 kg. Khoảng tin cậy 95 % của độ dốc, với hệ số Student 2,20 cho 11 bậc tự do, đi từ 0,722 đến 0,753. Nó chứa 3/4 mà không chứa 2/3.

Các phần dư nằm giữa $-0.057$ (gà mái) và $+0.060$ (các bò đực thiến 342 kg). Chúng không có xu hướng theo khối lượng, và chim với thú không tách nhau. Độ lệch chuẩn của chúng là 0,033 trong $\log_{10} P$, tức một hệ số $10^{0.033} = 1.08$. Đó chính là độ tản mát 8 % của Kleiber. Riêng 10 nhóm thú cho $0.739 \pm 0.008$, nên ba nhóm chim không làm lệch phép khớp.

## 2/3 đối đầu 3/4

@fig:bio-lab-ssr vẽ tổng $S$ theo mọi độ dốc cố định. Nó là một parabol có điểm thấp nhất tại độ dốc của phép khớp, nơi $S = 0.0123$. Tại 3/4, tổng là 0,0156, chỉ cao hơn một chút. Tại 2/3 nó là 0,122, cao gấp mười lần.

::: figure fig:bio-lab-ssr {fig=f1-08-lab-ssr width=0.8 interactive=bio-kleiber-fit}
Tổng bình phương các phần dư của đường tốt nhất có độ dốc cố định, theo độ dốc đó, cho 13 nhóm của Kleiber. Các dấu ở 2/3, 3/4 và độ dốc của phép khớp.
:::

Cao bao nhiêu thì là quá cao? Gần điểm thấp nhất, tổng tăng theo $S_\text{min} + S_{XX}(\alpha - \hat\alpha)^{2}$. Ở đây $\hat\alpha$ là độ dốc của phép khớp, còn $S_{XX}$ là tổng bình phương của $X - \bar X$. Lệch một độ bất định chuẩn của độ dốc thì $S$ tăng khoảng $S_\text{min}/11$, tức phương sai của một phần dư. Độ dốc 3/4 cách phép khớp 1,7 độ bất định chuẩn, còn 2/3 cách 10. Bảng của Kleiber bác bỏ 2/3. Nó không bác bỏ 3/4, mà cũng không bác bỏ 0,73.

## Hai con vật là chưa đủ

Sao không lấy số mũ từ hai con vật, như Chương 7 đã làm với hai kích thước? Người đàn ông và người phụ nữ cho 1,51. Chim gáy và bò đực thiến 679 kg cho 0,719. Chuột cống đực và người đàn ông cho 0,736.

Câu trả lời nằm ở độ tản mát. Mỗi điểm lệch khỏi đường thẳng khoảng $s = 0.033$. Vậy sai số của độ dốc từ hai điểm vào khoảng $\sqrt{2}\, s$ chia cho hiệu $X$ của chúng. Khối lượng của người đàn ông và người phụ nữ chỉ chênh 0,055 theo $X$, nên độ dốc của họ bất định cỡ 0,9. Chim gáy và bò đực thiến chênh 3,66 theo $X$, nên độ dốc của chúng chỉ bất định cỡ 0,013. Hai điểm chỉ cho số mũ chấp nhận được khi khối lượng của chúng cách xa nhau. Kể cả khi đó, phép khớp với mọi điểm còn kiểm tra được chính định luật.

::: check chk:bio-kleiber-lab
1. Đổi 1632 kcal mỗi ngày, nhiệt lượng của người đàn ông trong bảng Kleiber, sang oát.
2. Một phép khớp cho $S_\text{min} = 0.020$ từ 12 điểm, với $S_{XX} = 8.0$. Ước lượng độ bất định chuẩn của độ dốc.
3. Hai con vật có khối lượng chênh nhau 10 lần. Các điểm của chúng tản mát quanh đường thẳng cỡ 0,033. Số mũ lấy từ hai điểm này bất định cỡ bao nhiêu?
:::
