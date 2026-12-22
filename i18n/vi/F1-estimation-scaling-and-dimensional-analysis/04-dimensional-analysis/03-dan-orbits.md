---
title: Quỹ đạo và định luật thứ ba của Kepler
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/03-dan-orbits.md
source_hash: "292cbd87"
translator: agent:f1
reviewed_by: ""
---

Một hành tinh đi quanh Mặt Trời trên một quỹ đạo gần tròn. Chu kì $T$ của nó, năm của hành tinh, có thể phụ thuộc vào kích thước $a$ của quỹ đạo, vào hằng số hấp dẫn $G$ và vào khối lượng $M$ của Mặt Trời. Với một hình elip, $a$ là bán trục lớn, một nửa đường kính dài nhất. Danh sách bỏ ra ngoài khối lượng của hành tinh, nên định luật mà nó cho chỉ đúng với một vật có khối lượng nhỏ hơn nhiều so với vật ở tâm. Một hành tinh rơi về phía Mặt Trời như mọi vật rơi, với một gia tốc không phụ thuộc vào khối lượng của chính nó, giống như quả nặng của con lắc.

## Các số mũ

Thử $T = C\, a^{x} G^{y} M^{z}$, với $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$ từ @ex:dim-gravitation. Các phương trình là
$$ \mathsf{M}:\ -y + z = 0, \qquad \mathsf{L}:\ x + 3y = 0, \qquad \mathsf{T}:\ -2y = 1 . $$
Vậy $y = -\frac{1}{2}$, $z = -\frac{1}{2}$ và $x = \frac{3}{2}$, và
$$ T = C\sqrt{\frac{a^{3}}{GM}} . $$ {#eq:dan-kepler}
$G$ và $M$ có cùng số mũ, nên chúng chỉ xuất hiện dưới dạng tích $GM$. Bình phương của chu kì tỉ lệ với lập phương của kích thước quỹ đạo, $T^{2} \propto a^{3}$. Johannes Kepler tìm ra định luật này năm 1619 từ quỹ đạo của các hành tinh [@kepler1619], bảy mươi năm trước khi định luật hấp dẫn của Newton giải thích nó.

## Phép thử trên các hành tinh

Trên các trục log-log, @eq:dan-kepler là một đường thẳng có độ dốc $\frac{3}{2}$ cho các vật đi quanh cùng một tâm. @fig:dan-kepler vẽ tám hành tinh với dữ liệu của `nasa-planets` [@williams2026]. Một phép khớp bình phương tối thiểu với các lôgarit cho độ dốc $1.498 \pm 0.001$, với độ bất định lấy từ độ tản mát quanh đường thẳng. Bốn vệ tinh lớn của Sao Mộc [@williams2023jovian] cho $1.5002 \pm 0.0001$. Với các hành tinh, định luật đúng trên một khoảng gấp 78 lần của kích thước quỹ đạo.

::: figure fig:dan-kepler {fig=f1-04-kepler width=1 interactive=dan-kepler}
Chu kì của tám hành tinh và của bốn vệ tinh lớn của Sao Mộc theo kích thước quỹ đạo của chúng, trên các trục log-log. Mỗi nhóm nằm trên một đường thẳng có độ dốc 3/2. Đường của các vệ tinh cao hơn, vì Sao Mộc có khối lượng nhỏ hơn Mặt Trời.
:::

Hai đường thẳng song song, và khoảng cách giữa chúng là khối lượng. Ở cùng một kích thước quỹ đạo, @eq:dan-kepler cho tỉ số của các chu kì là $\sqrt{M_\odot/M_\text{J}}$, trong đó $M_\odot$ là khối lượng của Mặt Trời và $M_\text{J}$ là khối lượng của Sao Mộc. Với dữ liệu, $T/a^{3/2}$ của bốn vệ tinh trung bình gấp 32,36 lần giá trị của Trái Đất. Vậy Mặt Trời có khối lượng gấp $32.36^{2} = 1047$ lần Sao Mộc, không cần hằng số và không cần $G$. Các khối lượng trong bảng cho 1048.

::: example ex:dan-iss (Chu kì của một quỹ đạo thấp từ Mặt Trăng)
Mặt Trăng đi quanh Trái Đất trong 27,3 ngày ở $a = \qty{384000}{km}$ [@williams2026]. Trạm Vũ trụ Quốc tế bay ở độ cao 400 km trên bề mặt Trái Đất, Trái Đất có bán kính 6378 km. Tìm chu kì của trạm.

*Tỉ số.* Cả hai đều đi quanh Trái Đất, nên $C$, $G$ và $M$ như nhau, và $T \propto a^{3/2}$. Trạm có $a = 6378 + 400 = \qty{6778}{km}$.

*Chu kì.* $T = 27.3\ \mathrm{d} \times (6778/384\,000)^{3/2} = 0.0640\ \mathrm{d}$, tức là 92 min.

*Kiểm tra.* Trong một ngày 1440 min, trạm đi quanh Trái Đất khoảng 16 vòng, và phi hành đoàn thấy 16 lần mặt trời mọc.
:::

## Hằng số và khối lượng của Mặt Trời

Hằng số $C$ cần phương trình chuyển động. Tập Cơ học (M1), Chương 12, tìm ra $C = 2\pi$ cho một quỹ đạo tròn. Với hằng số đó, một hành tinh cho khối lượng của Mặt Trời.

::: example ex:dan-sun-mass (Khối lượng của Mặt Trời từ một năm)
Trái Đất đi quanh Mặt Trời trong 365,2 ngày [@williams2026] ở $a = \const{au}$. Tìm khối lượng của Mặt Trời với $C = 2\pi$ và $G = \const{G}$.

*Giải ra $M$.* Từ @eq:dan-kepler, $M = 4\pi^{2} a^{3}/(G T^{2})$.

*Các con số.* $T = 365.2 \times 86\,400\ \mathrm{s} = \qty{3.155e7}{s}$. Vậy $M = 4\pi^{2} \times (1.496 \times 10^{11})^{3}/(6.674 \times 10^{-11} \times (3.155 \times 10^{7})^{2}) = \qty{1.99e30}{kg}$.

*Kiểm tra.* Bảng cho $1.9884 \times 10^{30}$ kg [@williams2026]. Đáp số phù hợp đến ba chữ số của dữ liệu vào.
:::

::: check chk:dan-orbits
1. Sao Hỏa ở xa Mặt Trời gấp 1,52 lần Trái Đất. Tìm năm của Sao Hỏa theo năm Trái Đất.
2. Một vệ tinh của Sao Mộc và một hành tinh của Mặt Trời có quỹ đạo cùng kích thước. Vật nào có chu kì ngắn hơn?
3. Vì sao khối lượng của hành tinh không xuất hiện trong @eq:dan-kepler?
:::
