---
title: Các cỡ từ các hằng số
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/04-oom-natural-scales.md
source_hash: "28fea771"
translator: agent:f1
reviewed_by: ""
---

Phần lớn các nấc của các thang là do ngẫu nhiên. Trái Đất có thể lớn hơn một chút, và một người có thể nhỏ hơn một chút. Một số nấc không phải do ngẫu nhiên: các hằng số của vật lí cố định chúng. Mọi nguyên tử hiđrô trong vũ trụ có cùng một kích thước, và kích thước đó suy ra từ ba hằng số. Mục này tìm hai cỡ như vậy, kích thước của một nguyên tử và cỡ Planck.

## Kích thước của một nguyên tử

Một electron trong một nguyên tử được lực điện giữ ở gần hạt nhân. Vật lí lượng tử không cho nó rơi vào hạt nhân. Một electron bị giữ trong một vùng kích thước $r$ có động lượng khoảng $\hbar/r$, trong đó $\hbar$ là hằng số Planck rút gọn. Vì vậy nó có động năng khoảng $\hbar^{2}/(2 m_\mathrm{e} r^{2})$. Một nguyên tử nhỏ hơn tốn nhiều động năng hơn. Năng lượng điện, $-e^{2}/(4\pi\varepsilon_0 r)$, thấp hơn với một nguyên tử nhỏ hơn. Nguyên tử lấy kích thước ở đó tổng nhỏ nhất, và tổng đạt cực tiểu ở chỗ đạo hàm của nó theo $r$ bằng không:
$$ r = a_0 = \frac{4\pi\varepsilon_0 \hbar^{2}}{m_\mathrm{e} e^{2}} . $$ {#eq:oom-bohr-radius}
Độ dài này là [[bohr-radius>]]. Lập luận này còn thô, nhưng lí thuyết lượng tử đầy đủ của hiđrô cho cùng độ dài đó cho khoảng cách có khả năng nhất từ electron đến hạt nhân.

::: example ex:oom-bohr-radius (Bán kính Bohr từ các hằng số)
Hãy tìm bán kính Bohr từ các hằng số.

*Dữ liệu vào.* $\hbar = \const[4]{hbar}$, $m_\mathrm{e} = \const[4]{m_e}$, $e = \const[4]{e}$ và $\varepsilon_0 = \const[4]{epsilon_0}$.

*Độ dài.* Theo @eq:oom-bohr-radius,
$$ a_0 = \frac{4\pi\varepsilon_0 \hbar^{2}}{m_\mathrm{e} e^{2}} = \qty{5.29e-11}{m} . $$
*Kiểm tra.* Đường kính $2 a_0$ vào khoảng $10^{-10}$ m, nấc của nguyên tử trên thang độ dài. Tại $r = a_0$, tổng của hai năng lượng là $-\qty{2.18e-18}{J}$, tức là $-13.6$ eV, năng lượng làm electron của hiđrô thoát ra.
:::

Không nguyên tử nào nhỏ hơn $a_0$ nhiều hay lớn hơn nó quá vài lần, vì các electron của mọi nguyên tử tuân theo cùng một sự cân bằng.

## Cỡ Planck

Ba hằng số mô tả hấp dẫn, ánh sáng và vật lí lượng tử: $G$, $c$ và $\hbar$. Từ chúng, có một tổ hợp có đơn vị của độ dài, một tổ hợp có đơn vị của thời gian, một của khối lượng và một của năng lượng. Đây là các **đơn vị Planck**:
$$ l_\mathrm{P} = \sqrt{\frac{\hbar G}{c^{3}}} , \qquad t_\mathrm{P} = \frac{l_\mathrm{P}}{c} , \qquad m_\mathrm{P} = \sqrt{\frac{\hbar c}{G}} , \qquad E_\mathrm{P} = m_\mathrm{P} c^{2} . $$ {#eq:oom-planck-units}
Bạn có thể kiểm tra đơn vị của mỗi tổ hợp. Trong $\hbar G/c^{3}$, đơn vị J s nhân m³/(kg s²) chia cho m³/s³ cho m². Chương 4 chỉ cách tìm một tổ hợp như vậy khi bạn chưa biết nó, bằng phương pháp phân tích thứ nguyên.

::: example ex:oom-planck-length (Độ dài Planck)
Hãy tìm các đơn vị Planck, và so sánh chúng với các thang.

*Dữ liệu vào.* $\hbar = \const[4]{hbar}$, $G = \const[4]{G}$ và $c = \const{c}$.

*Các đơn vị.* Theo @eq:oom-planck-units,
$$ l_\mathrm{P} = \sqrt{\frac{\hbar G}{c^{3}}} = \qty{1.616e-35}{m} , \qquad t_\mathrm{P} = \frac{l_\mathrm{P}}{c} = \qty{5.391e-44}{s} , $$
$$ m_\mathrm{P} = \sqrt{\frac{\hbar c}{G}} = \qty{2.176e-8}{kg} , \qquad E_\mathrm{P} = m_\mathrm{P} c^{2} = \qty{1.956e9}{J} . $$
*Kiểm tra.* Độ dài Planck nhỏ hơn proton 20 bậc độ lớn, và thời gian Planck nhỏ hơn thời gian sống của quark top 19 bậc. Khối lượng Planck không nhỏ: nó vào khoảng một phần mười của hạt cát ở @ex:oom-sand-atoms. Năng lượng Planck vào khoảng năng lượng hóa học của một bình xăng ô tô đầy.
:::

Độ dài Planck không phải là một độ dài mà ai đó đã đo được. Không thứ gì mà ta có thể làm ra hay nhìn thấy đến gần nó. Đó là cỡ mà ở đó các hiệu ứng lượng tử của hấp dẫn phải lớn ngang các hiệu ứng khác. Ở đó, cả thuyết tương đối rộng lẫn vật lí lượng tử, mỗi lí thuyết tự nó, đều không mô tả được điều xảy ra. Vật lí chưa có lí thuyết nào đã được kiểm chứng ở đó. Độ dài Planck đánh dấu nơi các lí thuyết mà ta có dừng lại, chứ không phải một độ dài nhỏ nhất của tự nhiên.

@fig:oom-constants cho thấy hai cỡ trên thang độ dài. Bán kính Bohr ở giữa thang, giữa các vật của vật chất thường ngày. Độ dài Planck nằm xa bên dưới đáy của thang ở @fig:oom-opening, thấp hơn mọi thứ đã đo được 20 bậc độ lớn. Giữa hai cỡ là khoảng nơi các hạt của Mô hình Chuẩn tồn tại.

::: figure fig:oom-constants {fig=f1-02-constants width=0.8}
Thang độ dài từ $10^{-36}$ m đến $10^{27}$ m, với hai độ dài do các hằng số cố định. Chúng là bán kính Bohr $a_0$, từ $\hbar$, $m_\mathrm{e}$, $e$ và $\varepsilon_0$, và độ dài Planck $l_\mathrm{P}$, từ $\hbar$, $G$ và $c$. Thanh từ proton đến vũ trụ là phần của thang đã được đo.
:::

::: check chk:oom-natural-scales
1. $a_0$ thay đổi thế nào nếu khối lượng của electron lớn gấp đôi?
2. Hãy chứng tỏ rằng $\hbar c/G$ có đơn vị kg².
3. Bao nhiêu độ dài Planck xếp vừa bề ngang của một proton?
:::
