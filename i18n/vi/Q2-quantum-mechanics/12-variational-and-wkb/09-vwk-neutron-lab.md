---
title: "Thực hành: lần nảy thấp nhất"
source: content/Q2-quantum-mechanics/12-variational-and-wkb/09-vwk-neutron-lab.md
source_hash: "1ec8cb0a"
translator: agent
reviewed_by: ""
---

Ở @sec:vwk-neutrons, bạn đã tính rằng một neutron trên gương cần ít nhất $\qty{13.7}{\micro m}$. Trong bài thực hành này, bạn nhận số đếm của nhóm ở Grenoble. Bạn sẽ quyết định xem chúng có cho thấy độ cao ấy không, và rõ đến mức nào.

::: lab lab:vwk-neutrons (Một khe hẹp không cho gì lọt qua) {kind=data data=nesvizhevsky2005}
*Mục đích.* So số neutron đếm được sau một khe hẹp với hai ý tưởng. Theo ý tưởng thứ nhất, neutron là những quả bóng nhỏ. Theo ý tưởng thứ hai, chúng có một mức thấp nhất.

*Các con số đến từ đâu.* @tbl:vwk-counts cho tốc độ đếm sau khe của @fig:vwk-slit, với 22 độ cao của tấm nhám [@nesvizhevsky2005]. Các con số được đọc từ một hình trong bài báo. Mỗi tốc độ đếm đều chứa một phần nền: khi không có chùm neutron, máy đếm vẫn đếm $\qty{0.0006}{s^{-1}}$.

| $h$ (µm) | Tốc độ | Sai số | $h$ (µm) | Tốc độ | Sai số |
| --- | --- | --- | --- | --- | --- |
| 9.0 | 0.3 | 0.7 | 20.4 | 19.4 | 0.9 |
| 10.3 | 0.5 | 0.7 | 21.3 | 25.9 | 1.1 |
| 11.4 | 0.3 | 0.7 | 22.3 | 26.7 | 1.1 |
| 12.4 | 0.9 | 0.7 | 23.3 | 30.3 | 1.1 |
| 13.5 | 1.0 | 0.7 | 24.2 | 34.1 | 1.2 |
| 14.5 | 2.0 | 0.7 | 25.1 | 40.0 | 1.3 |
| 15.5 | 3.1 | 0.7 | 26.0 | 46.0 | 1.4 |
| 16.5 | 5.6 | 0.7 | 27.0 | 51.4 | 1.5 |
| 17.5 | 8.4 | 0.7 | 28.0 | 53.8 | 1.5 |
| 18.5 | 13.2 | 0.7 | 28.9 | 57.2 | 1.5 |
| 19.4 | 17.5 | 0.9 | 29.8 | 62.3 | 1.6 |

: Số neutron sau khe ứng với mỗi độ cao $h$ của khe. Tốc độ đếm và sai số của nó tính bằng số lần đếm trong 1000 giây. {#tbl:vwk-counts}

*Ý tưởng với những quả bóng.* Các quả bóng đi vào ở mọi độ cao và theo mọi hướng. Khe chỉ cho qua những quả không bao giờ lên quá $h$. Số quả ấy tỉ lệ với một diện tích trong mặt phẳng của vị trí và động lượng, như ở @fig:vwk-area. Diện tích này đi theo $h^{3/2}$, nên tốc độ đếm sẽ là
$$ N = c\,h^{3/2} . $$ {#eq:vwk-balls}

*Ý tưởng với một mức thấp nhất.* Dưới mức thứ nhất, không gì lọt qua. Ở cao hơn nhiều thì có nhiều mức, và các neutron lại xử sự như những quả bóng. Các tác giả nối hai phần ấy bằng một công thức đơn giản:
$$ N = c\,(h - X)^{3/2} \quad \text{với } h > X , \qquad N = 0 \quad \text{với } h < X . $$ {#eq:vwk-gap}

*Các bước làm.* Bạn cần giấy kẻ ô và một máy tính bỏ túi.

1. Trừ phần nền, 0,6, khỏi mỗi tốc độ đếm.
2. Nhìn năm hàng cuối. Với mỗi hàng, tính $c = N/h^{3/2}$. Lấy trung bình.
3. Với $c$ này, tính tốc độ đếm theo @eq:vwk-balls ở $h = 12{,}4$, 15,5 và $\qty{18.5}{\micro m}$. So với bảng.
4. Bây giờ nâng mỗi $N$ lên luỹ thừa $\frac23$. Theo @eq:vwk-balls, các số này nằm trên một đường thẳng qua điểm không. Theo @eq:vwk-gap, chúng nằm trên một đường thẳng bắt đầu ở $X$.
5. Vẽ $N^{2/3}$ theo $h$. Kẻ đường thẳng tốt nhất qua các điểm nằm trên $\qty{14}{\micro m}$.
6. Đọc $X$ ở nơi đường thẳng gặp trục. Thử đường dốc nhất và đường thoải nhất mà bạn còn chấp nhận được. Chúng cho bạn sai số.
7. Nhìn các điểm ở hai bên đường của bạn. Chúng nhảy lung tung, hay có một quy luật nào đó?
:::

Ở khe rộng nhất, cứ 16 giây có một neutron đến. Ở $\qty{15.5}{\micro m}$, bảy phút mới có một. Nhóm nghiên cứu đã đo nhiều ngày, còn bạn chỉ cần một giờ.

## Bạn sẽ thấy gì

Năm hàng cuối cho $c = 0{,}36$, tính theo số lần đếm trong 1000 giây và theo $\mathrm{\micro m^{3/2}}$. @tbl:vwk-balls cho thấy những quả bóng sẽ làm gì.

| $h$ (µm) | Bóng | Đo được, đã trừ nền |
| --- | --- | --- |
| 12.4 | 15.7 | $0.3 \pm 0.7$ |
| 15.5 | 22.0 | $2.5 \pm 0.7$ |
| 18.5 | 28.6 | $12.6 \pm 0.7$ |

: Tốc độ đếm, tính bằng số lần đếm trong 1000 giây. {#tbl:vwk-balls}

Ở $\qty{12.4}{\micro m}$, những quả bóng sẽ cho khoảng 16 lần đếm trong 1000 giây. Thực tế thì chỉ có phần nền. Hai con số cách nhau 15,4, mà sai số chỉ là 0,7. Vậy khoảng cách ấy lớn hơn 20 lần sai số. Neutron không phải là những quả bóng. Khe này cao gấp hàng tỉ lần kích thước của một neutron, thế mà nó vẫn đóng kín.

::: figure fig:vwk-counts {fig=q2-12-counts width=1}
Tốc độ đếm sau khe theo độ cao của khe, đã trừ nền. Đường xám là @eq:vwk-balls, đường đỏ là @eq:vwk-gap với $X = \qty{13}{\micro m}$. Các đường chấm cho thấy hai mức đầu của @ex:vwk-neutron.
:::

Đường thẳng ở bước 5 gặp trục ở gần $\qty{13}{\micro m}$, @fig:vwk-counts-read. Những đường nằm giữa 12 và $\qty{14}{\micro m}$ trông vẫn ổn. Vậy
$$ X = (13 \pm 1)\ \unit{\micro m} , $$
và mức thứ nhất ở $\qty{13.7}{\micro m}$ nằm trong phạm vi sai số. Với những quả bóng, đường thẳng phải đi qua điểm không.

::: figure fig:vwk-counts-read {fig=q2-12-counts-read width=1}
Cách đọc kết quả của bài thực hành. Luỹ thừa $\frac23$ của tốc độ đếm theo độ cao của khe, với đường thẳng tốt nhất cho các điểm trên $\qty{14}{\micro m}$. Những quả bóng sẽ nằm trên đường xám đi qua điểm không.
:::

Giờ đến bước 7. Các điểm không nhảy lung tung. Chúng nằm trên đường thẳng ở gần $\qty{20}{\micro m}$, dưới đường ấy ở gần $\qty{24}{\micro m}$, lại ở trên khi gần 26, và ở dưới tại phần cuối. Nếu có các mức, bạn chờ đợi một kiểu lượn sóng như thế. Ở mỗi mức mới, tốc độ đếm phải nhảy một bậc, và mức thứ hai nằm ở $\qty{24}{\micro m}$. Nhưng sóng ấy yếu, chẳng lớn hơn sai số bao nhiêu. Hãy gọi nó là một dấu hiệu, chứ chưa phải một bằng chứng.

## Vì sao không có những bậc sắc nét?

Nếu tấm nhám cắt bỏ mọi thứ chạm vào nó, tốc độ đếm sẽ nhảy ở mỗi mức. Trong số liệu, chỗ bắt đầu lại mềm. Lí do nằm ngay trong chương này. Các trạng thái có đuôi, như bạn thấy ở @fig:vwk-bouncer. Người ta có thể gặp một neutron ở mức thấp nhất tại $\qty{20}{\micro m}$, dù một quả bóng có cùng năng lượng sẽ quay lại ở 13,7. Vậy tấm nhám bắt được một số neutron này ngay cả khi nó treo cao hơn $h_1$. Bay qua khe mất $\qty{20}{ms}$, và trong thời gian ấy, một cái đuôi mỏng cũng đủ làm mất chúng.

Các tác giả đã làm một phép tính đầy đủ có kể đến những mất mát này. Họ tìm được $h_1 = 12{,}2$ và $h_2 = \qty{21.6}{\micro m}$, với sai số khoảng $\qty{2}{\micro m}$. Phần lớn sai số này đến từ độ cao của khe. Khó mà chỉnh được nó khi một hạt bụi giữa hai tấm đã lớn vài micrômét. Tấm gương rung của @sec:vwk-neutrons không cần đến độ cao này. Nó đo các bậc giữa những mức chính xác tới vài phần nghìn.

*Bài thực hành không cho thấy điều gì.* Nó cho thấy một neutron cần một độ cao tối thiểu, và độ cao ấy lớn bao nhiêu. Nó không cho thấy còn có những mức khác. Muốn thế, bạn cần đến sự cộng hưởng.

*Điều gì có thể sai.* Nếu đường của bạn gặp trục ở dưới $\qty{12}{\micro m}$, có lẽ bạn đã dùng các điểm dưới 14. Chúng là phần nền, và luỹ thừa $\frac23$ làm các số nhỏ thành lớn.

::: check chk:vwk-lab
1. Một người bạn quên trừ phần nền. Điều này dời $X$ theo hướng nào?
2. Một sai số ở độ cao của khe có giải thích được toàn bộ kết quả đối với những quả bóng không? Nó phải lớn bao nhiêu?
3. Người ta lặp lại thí nghiệm với những neutron bay chậm bằng một nửa. Điều gì thay đổi ở chỗ bắt đầu mềm?
:::
