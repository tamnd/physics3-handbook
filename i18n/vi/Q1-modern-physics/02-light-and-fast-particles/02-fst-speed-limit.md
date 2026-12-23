---
title: Giới hạn của tốc độ
source: content/Q1-modern-physics/02-light-and-fast-particles/02-fst-speed-limit.md
source_hash: "9823bb8e"
translator: agent
reviewed_by: ""
---

Cơ học Newton nói rằng một vật có thể chạy nhanh bao nhiêu cũng được, miễn là ta đẩy nó đủ lâu. Trong M1, lực tác dụng lên vật dọc theo chuyển động thì thực hiện công, và công trở thành động năng, $K = \frac{1}{2}mv^2$ (@thm:work-energy). Công càng lớn thì tốc độ càng lớn, không có giới hạn. Ta kiểm tra quy tắc này với electron, vì điện trường dễ dàng đẩy electron đến tốc độ cao. Phép thử cho thấy tốc độ có giới hạn.

## Tiên đoán của Newton

Một electron bắt đầu từ trạng thái nghỉ và đi qua hiệu điện thế $V$ nhận được động năng $K = eV$. Đây là công của lực điện, và nó đúng ở mọi tốc độ (@eq:pot-electronvolt). Nếu $K = \frac{1}{2}mv^2$, tốc độ là

$$
v = \sqrt{\frac{2K}{m}}.
$$ {#eq:fst-newton-speed}

Với một electron, $v$ đạt đến $c$ khi $K = \frac{1}{2}m_\mathrm{e}c^2 = \qty{255.5}{keV}$, năng lượng nhận được khi đi qua $\qty{255.5}{kV}$. Một ống tia X của bệnh viện làm việc ở hiệu điện thế đến khoảng $\qty{150}{kV}$, và một máy gia tốc nhỏ cho vài megavôn. Như vậy công thức tiên đoán các electron nhanh hơn ánh sáng trong nhiều phòng thí nghiệm. M1 đã ghi nhận vấn đề này (@sec:fast-electrons). Ở đây ta xem phép đo.

## Thí nghiệm của Bertozzi

::: experiment xp:fst-bertozzi (Tốc độ và động năng của các electron nhanh, 1964)
William Bertozzi ở MIT đã đo tốc độ của các electron có năm giá trị động năng, từ $\qty{0.5}{MeV}$ đến $\qty{15}{MeV}$ [@bertozzi1964]. Một máy gia tốc Van de Graaff cho các electron năng lượng của chúng; với các năng lượng cao nhất, một máy gia tốc thẳng đặt sau nó cho thêm năng lượng. Các electron đến thành từng chùm ngắn. Mỗi chùm đi qua một bộ thu thứ nhất, bay $L = \qty{8.4}{m}$ qua một ống chân không, và dừng lại trong một đĩa nhôm (@fig:fst-opening). Bộ thu và đĩa mỗi cái cho một xung điện, và một dao động kí cho thấy thời gian $t$ giữa hai xung. Ở hai năng lượng Bertozzi cũng đo năng lượng mà các electron mang đến đĩa, dưới dạng nhiệt. Thời gian của năm lần chạy, theo cách các tài liệu giảng dạy trích bài báo, nằm trong `data/Q1/bertozzi1964/`.
:::

Tốc độ là $v = L/t$. Bảng cho năm lần chạy. Với mỗi lần chạy, bảng ghi động năng $K$, thời gian bay $t$, tốc độ $v$, và tốc độ mà @eq:fst-newton-speed tiên đoán.

| $K$ (MeV) | $t$ ($10^{-8}$ s) | $v$ ($10^8$ m/s) | $v/c$ | $v/c$ theo Newton |
| --- | --- | --- | --- | --- |
| 0,5 | 3,23 | 2,60 | 0,867 | 1,40 |
| 1,0 | 3,08 | 2,73 | 0,910 | 1,98 |
| 1,5 | 2,92 | 2,88 | 0,960 | 2,42 |
| 4,5 | 2,84 | 2,96 | 0,987 | 4,20 |
| 15 | 2,80 | 3,00 | 1,001 | 7,66 |


Từ lần chạy đầu đến lần chạy cuối, động năng tăng 30 lần. Theo Newton, tốc độ phải tăng $\sqrt{30} = 5{,}5$ lần. Tốc độ đo được chỉ tăng 15 phần trăm. Ở $\qty{15}{MeV}$ các electron đi hết $\qty{8.4}{m}$ trong đúng thời gian ánh sáng cần, $\qty{2.80e-8}{s}$. Giá trị cuối của $v/c$ là 1,001, nhỉnh hơn 1 một chút. Nhưng phần dư này nhỏ hơn sai số của thời gian. Sai số một đơn vị ở chữ số cuối của $t$ làm $v$ đổi 0,4 phần trăm.

::: figure fig:fst-bertozzi-v2 {fig=q1-02-bertozzi-v2 width=0.8}
Bình phương tốc độ của các electron của Bertozzi theo động năng của chúng. Quy tắc của Newton $v^2 = 2K/m_\mathrm{e}$ là một đường thẳng qua gốc toạ độ, ra khỏi hình ở $\qty{0.34}{MeV}$. Các điểm đo uốn cong và tiến dần đến $c^2$ (nét đứt), và chúng không vượt qua nó.
:::

@fig:fst-bertozzi-v2 cho thấy số liệu theo cách mà quy tắc của Newton muốn: $v^2$ theo $K$ phải là một đường thẳng qua gốc toạ độ với độ dốc $2/m_\mathrm{e}$. Điểm đầu tiên đã nằm xa bên dưới đường thẳng, ở $v^2$ bằng 0,38 lần giá trị của Newton. Sau đó các điểm phẳng dần về phía $c^2$.

## Năng lượng vẫn đi vào

Có thể máy gia tốc đã không cho electron đúng năng lượng mà hiệu điện thế của nó chỉ ra? Bertozzi đã kiểm tra điều này. Các electron dừng lại trong đĩa nhôm, và động năng của chúng truyền vào đĩa dưới dạng nhiệt. Một cặp nhiệt điện đo độ tăng nhiệt độ của đĩa, từ đó suy ra nhiệt. Điện tích đến đĩa cho biết số electron. Nhiệt chia cho số electron là động năng của mỗi electron. Bertozzi đo đại lượng này ở hai năng lượng, và cả hai lần nó đều khớp với năng lượng từ máy gia tốc, trong phạm vi sai số của nhiệt lượng kế. Ông đã viết ra điều mà phép đo này cho thấy [@bertozzi1964]. Điện trường tác dụng lên electron đang chuyển động một lực theo hướng chuyển động, và lực này không phụ thuộc vào tốc độ của electron.

Vậy lực vẫn tác dụng, công vẫn được thực hiện, và năng lượng vẫn đến đĩa. Chỉ có tốc độ là không theo kịp. Quy tắc thất bại là $K = \frac{1}{2}mv^2$, không phải định lí động năng. Các electron của Bertozzi tuân theo một giới hạn mà không lượng công nào xoá bỏ được.

::: law law:fst-speed-limit (Giới hạn của tốc độ) {evidence=xp:fst-bertozzi lean="none: an empirical law here; Volume R1 derives it from the two postulates of relativity"}
Một vật có khối lượng chuyển động trong chân không chậm hơn ánh sáng, $v < c$, trong mỗi hệ quy chiếu quán tính, dù công thực hiện lên nó lớn đến đâu.
:::

Định luật đúng cho mọi vật đã được đo, từ electron đến hạt nhân. Các proton của Máy va chạm Hadron Lớn ở CERN có động năng $\qty{6.8}{TeV}$. Con số này gấp 7200 lần năng lượng nghỉ của chúng, đại lượng mà mục sau định nghĩa. Vậy mà chúng vẫn chậm hơn ánh sáng một phần $10^8$. Chưa có thí nghiệm nào tìm thấy vật có khối lượng chuyển động với tốc độ $c$ hay lớn hơn.

Như vậy tốc độ ngừng tăng, và mục sau giải thích lí do bằng động lượng và năng lượng của thuyết tương đối. Lực vẫn làm động lượng thay đổi với tốc độ $\mathrm{d}p/\mathrm{d}t = F$. Nhưng khi gần $c$, động lượng thay đổi nhiều mà tốc độ chỉ thay đổi ít.

::: check chk:fst-speed-limit
1. Một electron phải đi qua hiệu điện thế bao nhiêu để $K = \frac{1}{2}mv^2$ cho tốc độ $c$?
2. Năng lượng của Bertozzi tăng 30 lần. Tốc độ tăng bao nhiêu lần, theo Newton và trong phép đo?
3. Nhiệt lượng kế ở cuối ống cho thấy điều gì?
:::
