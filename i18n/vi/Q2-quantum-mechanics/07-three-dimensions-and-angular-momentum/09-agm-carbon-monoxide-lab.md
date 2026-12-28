---
title: "Thực hành: đo một liên kết bằng sóng vô tuyến"
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/09-agm-carbon-monoxide-lab.md
source_hash: "aef695b5"
translator: agent
reviewed_by: ""
---

Các vạch ở phần mở đầu nằm gần đúng ở 1, 2, 3 và 4. Vì sao chỉ gần đúng? Trong bài thực hành này, bạn sẽ xem độ lệch nhỏ ấy là chuyện nghiêm túc. Bạn bắt đầu với mười bốn tần số vô tuyến và kết thúc với một màu của ánh sáng hồng ngoại mà không kính thiên văn vô tuyến nào nhìn thấy. Một máy tính bỏ túi, giấy và thước kẻ là đủ.

::: lab lab:agm-carbon-monoxide (Mười bốn vạch biết những gì) {kind=data data=jpl-co-rotation}
*Mục tiêu.* Tìm độ dài liên kết của cacbon monoxit, và xem phân tử dài ra thế nào khi nó quay nhanh hơn. Từ đó tìm độ cứng của liên kết và tần số dao động của nó.

*Các con số từ đâu ra?* Các vạch của khí này đã được đo trong phòng thí nghiệm. Danh mục của Phòng thí nghiệm Sức đẩy Phản lực (JPL) tập hợp chúng lại [@pickett1998]. @tbl:agm-co-lines ghi mười bốn vạch đầu. Ở đây $l$ là số của mức trên. Các sai số không quá $\qty{0.013}{MHz}$.

| $l$ | $\nu$ (MHz) | $l$ | $\nu$ (MHz) |
| --- | --- | --- | --- |
| 1 | 115271,202 | 8 | 921799,700 |
| 2 | 230538,000 | 9 | 1036912,393 |
| 3 | 345795,990 | 10 | 1151985,452 |
| 4 | 461040,768 | 11 | 1267014,486 |
| 5 | 576267,931 | 12 | 1381995,105 |
| 6 | 691473,076 | 13 | 1496922,909 |
| 7 | 806651,806 | 14 | 1611793,518 |

: Các vạch đo được của cacbon monoxit. {#tbl:agm-co-lines}

*Các bước làm.*

1. Tính $\nu/l$ cho từng vạch, lấy hai chữ số thập phân. Với một cái que có độ dài cố định, mọi kết quả sẽ bằng nhau. Còn ở đây bạn thấy gì?
2. Vẽ $\nu/l$ theo $l^2$. Cho trục đứng chạy từ 115120 đến $\qty{115280}{MHz}$.
3. Kẻ một đường thẳng qua các điểm. Đọc giá trị $a$ của nó tại $l^2 = 0$ và độ dốc $-b$. Dùng điểm đầu và điểm cuối là đủ tốt.
4. Với một cái que gần như không quay, $a = \hbar^2/(hI)$. Hãy tìm $I$ và độ dài liên kết $r_0$ như trong @ex:agm-co-size.
5. Tìm độ cứng của liên kết từ $k = 2ha^2/(b\,r_0^2)$, và tần số dao động từ $f = \sqrt{2a^3/b}$. Cả hai công thức được chứng minh bên dưới. Trước hết hãy thử tự tìm ra chúng.
6. Tính bước sóng $c/f$ và số sóng $f/c$. So sánh với bảng các mức mà bạn đã dùng trong @lab:qho-molecule.
7. Từ $a$ và $b$, hãy dự đoán vạch có $l = 15$.
:::

## Độ dốc từ đâu ra

Một phân tử đang quay bị kéo dãn ra, như hai người trượt băng nắm tay nhau mà xoay. Liên kết là một lò xo có độ cứng $k$, nên nó nhường một chút, và mômen quán tính tăng lên. Điều này làm năng lượng thay đổi thế nào?

::: derivation der:agm-stretch (Một cái que biết nhường)
Cho liên kết dài thêm một đoạn $s$. Năng lượng gồm số hạng hàng rào và lò xo:
$$ E(s) = \frac{L^2}{2\mu(r_0 + s)^2} + \tfrac12ks^2 \approx \frac{L^2}{2I}\left(1 - \frac{2s}{r_0}\right) + \tfrac12ks^2 . $$
Điểm thấp nhất nằm ở $s = L^2/(Ikr_0)$. Ở đó năng lượng là
$$ E = \frac{L^2}{2I} - \frac{L^4}{2I^2r_0^2k} . $$ {#eq:agm-stretched}
Bây giờ hãy thay $L^2 = l(l + 1)\hbar^2$ và trừ đi mức $l - 1$. Số hạng thứ nhất cho $\hbar^2l/I$, như trước. Với số hạng thứ hai, bạn cần
$$ l^2(l + 1)^2 - (l - 1)^2l^2 = 4l^3 . $$
Vậy
$$ \frac{\nu}{l} = a - b\,l^2 , \qquad a = \frac{\hbar^2}{hI} , \qquad b = \frac{2\hbar^4}{hI^2r_0^2k} = \frac{2ha^2}{r_0^2k} . $$ {#eq:agm-lab-line}
Bước cuối dùng $\hbar^2/I = ha$. Giải ra $k$ thì được công thức thứ nhất. Với dao động, $f = \frac{1}{2\pi}\sqrt{k/\mu}$. Vì $\mu r_0^2 = I = h/(4\pi^2a)$, mọi độ dài và khối lượng đều bị giản ước, và còn lại $f^2 = 2a^3/b$.
:::

Hãy nhìn lại công thức cuối. Trong đó chỉ có toàn tần số. Phân tử cho bạn biết nó dao động nhanh đến đâu, trong khi nó chỉ quay.

## Bạn sẽ thấy gì

Các giá trị $\nu/l$ giảm từ 115271,20 xuống $\qty{115128.11}{MHz}$, tức là khoảng một phần 800. Vẽ theo $l^2$ thì chúng nằm trên một đường thẳng, @fig:agm-lab-line. Không điểm nào lệch quá $\qty{0.01}{MHz}$.

::: figure fig:agm-lab-line {fig=q2-07-lab-line width=1}
Tần số đo được của các vạch chia cho $l$, vẽ theo $l^2$. Đường liền là đường khớp tốt nhất với cả mười bốn điểm. Đường đứt nét là điều mà một cái que có độ dài cố định sẽ cho.
:::

| Đại lượng | Giá trị của bạn | So sánh |
| --- | --- | --- |
| $a$ | $\qty{115271.93}{MHz}$ | |
| $b$ | $\qty{0.734}{MHz}$ | |
| $r_0$ | $\qty{113.1}{pm}$ | 112,8, điểm thấp nhất của giếng |
| $k$ | $\qty{1876}{N/m}$ | 1902, từ hồng ngoại |
| $f$ | $\qty{64.6}{THz}$ | |
| $f/c$ | $\qty{2155}{cm^{-1}}$ | 2143 cho bậc đầu tiên, 2170 cho parabol |
| vạch 15 | $\qty{1726602.3}{MHz}$ | 1726602,5 trong danh mục |

: Kết quả của bài thực hành. {#tbl:agm-lab-result}

*Màu ấy.* Số sóng $\qty{2155}{cm^{-1}}$ nghĩa là bước sóng $\qty{4.64}{\micro m}$. Dải phổ đo được có chính giữa ở $\qty{4.67}{\micro m}$. Bạn đã tìm ra nó chỉ bằng các vạch vô tuyến, với sai số chưa đến một phần trăm.

*Vì sao không chính xác hơn?* Liên kết không phải là một lò xo hoàn hảo. Hai con số ở cột cuối của hàng $f/c$ cho thấy điều này ảnh hưởng đến đâu. Giá trị của bạn nằm giữa hai số ấy.

*Nó dãn ra bao nhiêu?* Từ $s = L^2/(Ikr_0)$, liên kết dài thêm $\qty{0.0007}{pm}$ với $l = 1$ và $\qty{0.076}{pm}$ với $l = 14$. Như thế chưa đến một phần nghìn, @fig:agm-lab-spring. Vậy mà các vạch vẫn cho thấy điều đó, vì người ta đo được tần số đến tám chữ số.

::: figure fig:agm-lab-spring {fig=q2-07-lab-spring width=0.85}
Liên kết của cacbon monoxit dài thêm bao nhiêu khi phân tử quay, tính từ $s = L^2/(Ikr_0)$ với các con số của @tbl:agm-lab-result.
:::

*Vạch cuối cho biết gì?* Bạn đã dự đoán nó từ các vạch khác. Danh mục có giá trị của vạch này từ một phép khớp lớn hơn, và hai số chỉ khác nhau $\qty{0.2}{MHz}$ trên 1,7 triệu. Phần chênh nhỏ còn lại cũng có nguyên nhân. Ta đã dừng ở số hạng có $l^2$. Khi $l$ lớn hơn, số hạng kế tiếp, có $l^4$, bắt đầu đáng kể.

::: check chk:agm-lab
1. Một người bạn vẽ $\nu/l$ theo $l$ chứ không theo $l^2$. Bạn ấy nhận ra có gì đó sai bằng cách nào?
2. Nếu bạn lấy nhầm đồng vị của cacbon thì kết quả nào thay đổi: $a$, $b$, $r_0$, $f$?
3. Một phân tử mềm hơn nhiều có cùng giá trị $a$. Số $b$ của nó lớn hơn hay nhỏ hơn?
:::
