---
title: "Thực hành: thử các mức trên những vạch thật"
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/10-hyd-levels-lab.md
source_hash: "9c3fd104"
translator: agent
reviewed_by: ""
---

Mọi công thức của chương này đều dựa vào một kết quả, $E_n = -E_\mathrm{R}/n^2$. Bạn đã suy ra nó từ một phương trình. Có thể thiên nhiên không biết đến phương trình ấy. Ở cuốn Q1, bạn đã thử công thức trên bước sóng của từng vạch (@lab:bhr-milestone). Bây giờ hãy thử chính các mức, lần lượt từng mức, và nhìn cho kĩ. Sẽ có một chút gì đó còn thừa ra.

::: lab lab:hyd-levels (Cái còn thừa ra) {kind=data data=nist-h-lines}
*Mục tiêu.* Từ các vạch đã đo, hãy tìm xem ba mức đầu tiên của hiđrô nằm sâu bao nhiêu, rồi so với $1/n^2$. Hãy làm như thế với đơteri. Sau đó hãy xác định xem lí thuyết mắc loại sai lệch nào.

*Các con số lấy từ đâu.* Các vạch được đo ở nhiều phòng thí nghiệm, và NIST tập hợp chúng lại [@kramida2026]. @tbl:hyd-lines cho một số vạch, tính trong chân không. Mỗi vạch là một nhóm hẹp, và bảng cho vị trí giữa nhóm. Chỉ có vạch đầu tiên của đơteri là ngoại lệ, và ta sẽ trở lại với nó. Với các vạch đo trong không khí, chúng tôi đã nhân với chiết suất của không khí [@edlen1966].

| Bước | Hiđrô: $\lambda$ (nm) | Bước | Đơteri: $\lambda$ (nm) |
| --- | --- | --- | --- |
| 1 đến 2 | 121.5670 | 1 đến 2 | 121.53379 |
| 2 đến 5 | 434.1692 | 2 đến 4 | 486.1359 |
| 2 đến 6 | 410.2892 | 2 đến 5 | 434.0503 |
| 2 đến 7 | 397.1198 | 2 đến 6 | 410.1776 |
| 2 đến 9 | 383.6485 | 2 đến 7 | 397.0115 |
| 3 đến 5 | 1282.1578 | | |
| 3 đến 14 | 860.0752 | | |
| 3 đến 17 | 846.9587 | | |

: Các vạch đã đo, ghi bằng bước sóng trong chân không. Bước 2 đến 5 nghĩa là vạch nối hai mức $n = 2$ và $n = 5$. {#tbl:hyd-lines}

*Lí thuyết nói gì.* Độ sâu của mức $n$, tính bằng số sóng, là $T_n = R_\mathrm{H}/n^2$. Các hằng số của tự nhiên và khối lượng của proton cho $R_\mathrm{H} = \qty{109677.583}{cm^{-1}}$. Với đơteri thì là $R_\mathrm{D} = \qty{109707.427}{cm^{-1}}$.

*Các bước làm.* Bạn cần một máy tính hiện ít nhất tám chữ số.

1. Lấy một vạch nối mức dưới $m$ với mức trên $n$. Số sóng của nó là $1/\lambda = T_m - T_n$. Mức trên nhỏ, nên hãy lấy $T_n$ từ lí thuyết. Khi ấy vạch này đo mức dưới: $T_m = 1/\lambda + R_\mathrm{H}/n^2$. Chú ý rằng $1/\lambda$ tính bằng $\mathrm{cm^{-1}}$ là $10^7$ chia cho $\lambda$ tính bằng nanômét.
2. Làm như thế cho bốn vạch có $m = 2$. Chúng có cho cùng một $T_2$ không? Lấy trung bình.
3. So với $R_\mathrm{H}/4$. Hiệu số là độ lệch $G_2$.
4. Tìm $T_3$ và $G_3$ theo cách ấy từ ba vạch.
5. Với $T_1$, dùng vạch đầu tiên và cộng thêm $T_2$ mà bạn đã đo được.
6. Chia mỗi độ lệch cho mức của nó. Ghi kết quả theo phần triệu.
7. Lặp lại các bước 1 đến 6 cho đơteri với $R_\mathrm{D}$.
8. Bây giờ hãy tìm nguyên nhân. Nếu $R_\mathrm{H}$ sai thì ba con số ở bước 6 phải như thế nào? Chúng có như thế không?
:::

Hãy tự làm trước khi đọc tiếp. Việc tính mất chừng nửa giờ.

## Bạn sẽ thấy gì

Trước hết hãy nhìn toàn cảnh. Nếu vẽ $1/\lambda$ theo $1/m^2 - 1/n^2$ thì mọi vạch nằm trên một đường thẳng đi qua gốc, @fig:hyd-lab-line. Mắt thường không thấy sai chỗ nào. Lí thuyết của chương này qua được bài thử.

::: figure fig:hyd-lab-line {fig=q2-08-lab-line width=1}
Mọi vạch đã đo của hiđrô có mức dưới là 1, 2 hoặc 3 trong các bảng của NIST. Đường thẳng có độ dốc $R_\mathrm{H}$, và không được chỉnh cho khớp.
:::

Bây giờ hãy nhìn các mức. Với $m = 2$, bốn vạch cho 27419.60, 27419.65, 27419.64 và $\qty{27419.57}{cm^{-1}}$. Các bước sóng trải từ 384 đến $\qty{434}{nm}$, vậy mà các vạch khớp nhau về mức này đến ba phần triệu. Nhưng lí thuyết nói là 27419.40. Mức nằm sâu hơn $\qty{0.22}{cm^{-1}}$.

| Mức | Độ sâu đo được | Lí thuyết | Độ lệch | Độ lệch theo phần triệu |
| --- | --- | --- | --- | --- |
| hiđrô, 1 | 109678.78 | 109677.58 | 1.20 | 10.9 |
| hiđrô, 2 | 27419.61 | 27419.40 | 0.22 | 8.0 |
| hiđrô, 3 | 12186.46 | 12186.40 | 0.06 | 5.2 |
| đơteri, 1 | 109708.75 | 109707.43 | 1.32 | 12.1 |
| đơteri, 2 | 27427.10 | 27426.86 | 0.25 | 9.1 |

: Các mức ghi bằng số sóng, tính theo $\mathrm{cm^{-1}}$. Mức nào cũng nằm sâu hơn lí thuyết nói. {#tbl:hyd-lab-result}

Mức đầu tiên của đơteri có vẻ sâu hơn của hiđrô, với độ lệch lớn hơn $\qty{0.12}{cm^{-1}}$. Đó không phải là do hạt nhân. Vạch đầu tiên của đơteri là một cặp vạch, và bước sóng của nó được đo chính xác đến mức con số này thuộc về vạch mạnh hơn trong cặp. Theo các mức trong bảng của NIST, vạch mạnh hơn nằm cao hơn điểm giữa của cặp $\qty{0.12}{cm^{-1}}$. Nếu lấy điểm giữa, độ lệch của đơteri giảm còn khoảng 1,2, như ở hiđrô.

Với mọi vạch trong các bảng, độ lệch là $0{,}215 \pm 0{,}010$ cho $n = 2$ và $0{,}060 \pm 0{,}004$ cho $n = 3$, @fig:hyd-lab-gaps. Vậy các độ lệch là có thật. Lí thuyết đúng đến một phần $10^5$, và ở chữ số tiếp theo thì nó sai.

::: figure fig:hyd-lab-gaps {fig=q2-08-lab-gaps width=1}
Độ lệch giữa độ sâu đo được và độ sâu tính được của các mức $n = 2$ và $n = 3$. Mỗi điểm là một vạch có sai số dưới $\qty{0.1}{cm^{-1}}$, và thanh đứng là sai số ấy. Các dải màu cho biết trung bình của mọi vạch. Nếu lí thuyết không sai thì mọi điểm sẽ nằm rải quanh số không.
:::

## Đi tìm nguyên nhân

Một chút dư nhỏ đáng giá hơn một sự khớp hoàn hảo, vì nó cho bạn biết một điều gì đó. Hãy xét lần lượt từng kẻ tình nghi.

*Một hằng số sai?* Nếu $R_\mathrm{H}$ quá nhỏ thì mọi mức sẽ sai theo cùng một tỉ lệ. Các tỉ lệ ở đây là 10,9, 8,0 và 5,2 phần triệu. Vậy không phải tại hằng số. Và đơteri cho thấy cùng một điều với một hằng số khác.

*Kích thước của proton?* Bên trong proton, lực hút yếu hơn so với $1/r$. Điều này làm các mức nông hơn, còn các mức của ta lại sâu hơn. Ngoài ra nó còn quá nhỏ, chưa bằng một phần mười nghìn độ lệch ấy (@ex:hyd-muon).

*Một thứ gì đó ở gần proton?* Hãy so các độ lệch với độ hụt lượng tử ở @eq:hyd-defect. Một độ hụt nhỏ làm mức sâu thêm $2R_\mathrm{H}\,\delta/n^3$. Từ các độ lệch, bạn có $\delta = 5{,}5$, 8,0 và 7,8 phần triệu cho $n = 1$, 2 và 3. Nó không phải là hằng số, nhưng thay đổi ít, trong khi chính độ lệch giảm đi 20 lần. Vậy hiđrô xử sự như natri với một cái lõi tí hon. Phần lực hút thêm vào phải nằm ở nơi electron gần proton.

*Tốc độ.* Ở gần proton, electron nhanh nhất. Trong Mục 7, bạn đã thấy $(v/c)^2$ vào khoảng $5{,}3 \times 10^{-5}$ ở trạng thái cơ bản. Độ lệch của trạng thái cơ bản bằng chừng một phần năm số ấy. Ion He⁺ củng cố mối nghi này. Ở đó tốc độ gấp đôi, nên $(v/c)^2$ gấp bốn. Trong cuốn Q1, độ lệch của trạng thái cơ bản của nó cũng ra gấp bốn (@sec:bhr-limits).

Vậy các dấu vết dẫn đến thuyết tương đối. Ta đã dùng động năng của Newton, mà electron thì hơi quá nhanh đối với nó. Đây chưa phải là toàn bộ câu trả lời. Một máy đo chính xác cho thấy mỗi vạch là một nhóm gồm nhiều vạch, và spin cũng góp phần vào đó. Chương 11 tính tất cả những điều này, và khi ấy các độ lệch biến mất.

::: check chk:hyd-lab
1. Một người bạn quên rằng bước sóng của các vạch Balmer được đo trong không khí, nên có $T_2$ quá lớn. Lớn hơn chừng bao nhiêu phần triệu? Chiết suất của không khí là 1,00028.
2. Vì sao việc lấy mức trên $T_n$ từ lí thuyết hầu như không gây hại? Hãy ước lượng độ lệch của nó với $n = 7$.
3. Độ lệch của hiđrô và của đơteri gần bằng nhau, dù hai hạt nhân khác nhau về kích thước và khối lượng. Điều này nói gì về nguyên nhân?
:::
