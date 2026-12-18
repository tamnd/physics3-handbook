---
title: Quỹ đạo
source: content/M1-mechanics/12-orbits/index.md
source_hash: "56779b00"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:opening-mars-ellipse {fig=m1-12-opening-mars-ellipse width=1.0 alt="Two panels. Left: four nested closed paths around the Sun, the orbits of Mercury, Venus, the Earth and Mars, drawn from measured positions. Right: the orbit of Mars, larger, with twelve dots at equal steps of time; the dots are farther apart near the Sun. The Sun sits at a focus, away from the centre of the ellipse, and two shaded slices of one time step each, a long thin one and a short wide one, have the same area."}
Quỹ đạo của các hành tinh vòng trong, vẽ từ các vị trí của JPL Horizons [@park2021; @horizons2026]. (a) Sao Thủy, Sao Kim, Trái Đất và Sao Hỏa, mỗi hành tinh trong một vòng quỹ đạo, nhìn từ phía trên mặt phẳng quỹ đạo của Trái Đất, Mặt Trời ở $S$. (b) Riêng Sao Hỏa, phóng to gấp đôi, tại mười hai thời điểm cách đều nhau. Mặt Trời nằm ở một tiêu điểm của elip, không nằm ở tâm $C$ của nó. Hai hình quạt tô màu được quét trong những khoảng thời gian bằng nhau và có diện tích bằng nhau.
:::

Hãy nhìn quỹ đạo của Sao Hỏa trong @fig:opening-mars-ellipse. Nó gần như là một đường tròn: đường kính ngắn nhất chỉ ngắn hơn đường kính dài nhất 0,4 phần trăm. Nhưng Mặt Trời không nằm ở tâm của đường gần tròn này. Nó lệch sang một bên 0,142 au, tại một điểm gọi là tiêu điểm. Lúc gần nhất, Sao Hỏa cách Mặt Trời 1,381 au, và lúc xa nhất là 1,666 au. Gần Mặt Trời nó chuyển động nhanh, xa Mặt Trời nó chuyển động chậm. Trong những khoảng thời gian bằng nhau, đoạn thẳng nối Mặt Trời với Sao Hỏa quét được những diện tích bằng nhau.

Johannes Kepler tìm ra các quy luật này từ các quan sát của Tycho Brahe, vào khoảng năm 1605, mà không có lí thuyết nào giải thích vì sao chúng đúng. Vì sao là một elip, mà không phải một đường tròn hay một hình quả trứng? Vì sao Mặt Trời ở một tiêu điểm, mà không ở tâm? Vì sao các diện tích bằng nhau? Năm 1687, Isaac Newton trả lời cả ba câu hỏi [@newton1687] bằng một định luật lực, định luật vạn vật hấp dẫn của Chương 11, cùng với định luật II của ông. Chương này đi theo con đường của ông với các công cụ của tập sách này. Định luật bảo toàn động lượng góc cho các diện tích bằng nhau, định luật bảo toàn năng lượng cho các điểm quay lui, và một phương trình chuyển động cho đường elip.

Sau đó, cũng các phương trình ấy cho bạn chu kì của Trạm Vũ trụ Quốc tế và các lần đốt động cơ để đưa một vệ tinh từ quỹ đạo thấp lên quỹ đạo địa tĩnh. Chúng còn cho khối lượng của Mặt Trời từ độ dài của một năm, và khối lượng của Sao Mộc từ các vệ tinh của nó. Cuối chương, bạn tự khớp một elip với các vị trí của Sao Hỏa, và quan sát một con lắc quét những diện tích bằng nhau trên mặt bàn của bạn.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu ba định luật Kepler và kiểm tra chúng với quỹ đạo đo được của các hành tinh;
- chứng tỏ rằng một lực xuyên tâm giữ cho động lượng góc không đổi, và từ đó suy ra mặt phẳng quỹ đạo và định luật diện tích;
- dùng định luật bảo toàn năng lượng và bảo toàn động lượng góc để đưa bài toán Kepler về một chuyển động một chiều, và đọc các loại quỹ đạo từ thế năng hiệu dụng;
- suy ra quỹ đạo $r = p/(1 + e\cos\theta)$ và định luật I Kepler, và tìm $e$ từ năng lượng và động lượng góc;
- suy ra định luật III Kepler với khối lượng của cả hai vật, và tìm khối lượng của một ngôi sao hay một hành tinh từ một quỹ đạo;
- dùng phương trình vis-viva để tìm tốc độ tại mỗi điểm của quỹ đạo, và tính các lần đốt động cơ của một quỹ đạo chuyển Hohmann;
- khớp một elip với các vị trí của Sao Hỏa và nêu $a$ và $e$ cùng với độ bất định của chúng;
- tính chu kì của ISS từ các yếu tố quỹ đạo của nó và so sánh với chu kì đo được.

## Bạn đã sẵn sàng chưa?

1. Một hạt khối lượng 0,2 kg chuyển động với tốc độ 3 m/s dọc theo đường thẳng $y = 2\ \mathrm{m}$, theo chiều $+x$. Tìm động lượng góc của nó đối với gốc tọa độ. Định nghĩa ở Chương 9.
2. Tìm thế năng hấp dẫn của một vệ tinh 1000 kg ở cách tâm Trái Đất 7000 km, chọn mốc thế năng ở vô cùng. Dùng $GM_\oplus = 3{,}986 \times 10^{14}\ \mathrm{m^3/s^2}$. Công thức ở Chương 11.
3. Một viên bi lăn trong một cái bát có thế năng $U(x) = x^2$ (tính bằng jun, với $x$ tính bằng mét) và năng lượng toàn phần 4 J. Viên bi chuyển động giữa hai giá trị nào của $x$? Giản đồ năng lượng ở Chương 6.
4. Elip $x^2/25 + y^2/9 = 1$ có các tiêu điểm trên trục $x$. Tìm chúng. Đọc math3:S24, Chương 4 và 5, về các đường conic và tiêu điểm của chúng, và Chương 7 về các đường cong trong tọa độ cực.

Các đáp án là $1{,}2\ \mathrm{kg\,m^2/s}$, hướng theo $-z$; $-5{,}69 \times 10^{10}\ \mathrm{J}$; giữa $-2\ \mathrm{m}$ và $+2\ \mathrm{m}$; $(\pm 4, 0)$.

## Dự đoán

Một vệ tinh chuyển động trên một quỹ đạo tròn. Trong vài giây, nó đốt động cơ về phía trước, theo chiều chuyển động, nên nó chuyển động nhanh hơn một chút. Nửa vòng quỹ đạo sau, nó ở cao hơn hay thấp hơn trước? Nó nhanh hơn hay chậm hơn trước? Hãy viết câu trả lời của bạn ra trước khi đọc tiếp. Mục 12.6 trả lời cả hai câu hỏi, và câu trả lời cho câu hỏi thứ hai làm hầu hết mọi người ngạc nhiên.
