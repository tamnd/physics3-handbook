---
title: Phép đo nhiệt lượng
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/02-cal-calorimetry.md
source_hash: "3de04c1e"
translator: agent
reviewed_by: ""
---

Không có dụng cụ nào đọc thẳng ra nhiệt lượng, vậy làm sao đo được nhiệt dung của một khối đồng? Ta để khối đồng làm nóng một vật đã biết nhiệt dung, như nước, rồi đọc nhiệt kế. Đó là **phép đo nhiệt lượng**. Dụng cụ của nó là một bình giữ được nhiệt, một nhiệt kế và nguyên lí thứ nhất.

## Phương pháp hỗn hợp

Đặt vài vật có nhiệt độ khác nhau chung vào một bình kín. Nhiệt truyền từ vật nóng hơn sang vật lạnh hơn, cho đến khi tất cả cùng đạt một nhiệt độ cuối $T_\mathrm{f}$. Giả sử không có nhiệt lượng nào đi qua thành bình và không có công nào được thực hiện. Khi đó nguyên lí thứ nhất cho biết nội năng của cả hệ không đổi. Vật thứ $i$ có nhiệt dung không đổi $C_i$ và nhiệt độ ban đầu $T_i$. Nội năng của nó thay đổi một lượng $C_i(T_\mathrm{f} - T_i)$, và tổng các thay đổi này bằng không:
$$ \sum_i C_i \,(T_\mathrm{f} - T_i) = 0 . $$
Giải ra $T_\mathrm{f}$:
$$ T_\mathrm{f} = \frac{\sum_i C_i T_i}{\sum_i C_i} . $$ {#eq:cal-mixture}
Nhiệt độ cuối là trung bình của các nhiệt độ ban đầu, mỗi nhiệt độ có trọng số là nhiệt dung của vật tương ứng. Vì thế nó nằm giữa nhiệt độ thấp nhất và cao nhất, và vật có $C$ lớn nhất kéo nó về phía mình mạnh nhất. Với hai vật, quy tắc trở thành: nhiệt lượng vật nóng toả ra bằng nhiệt lượng vật lạnh thu vào.

Quy tắc này đúng khi có đủ bốn điều kiện. Không có nhiệt lượng đi ra hay đi vào bình. Không có công được thực hiện, nên que khuấy phải quay chậm. Mỗi $C_i$ không đổi trong khoảng nhiệt độ của nó. Không vật nào nóng chảy hay sôi, vì @sec:cal-latent-heat sẽ cho thấy những quá trình đó cần nhiệt lượng mà nhiệt độ không đổi.

## Lời giải cho câu hỏi dự đoán

Giờ ta trả lời được câu hỏi của @fig:cal-predict. Mỗi khối có khối lượng \qty{1}{kg}, nên nhiệt dung của nó tính bằng jun trên kelvin có cùng trị số với $c$. Đồng có \qty{385}{J/K}, còn nước có \qty{4186}{J/K}. Theo @eq:cal-mixture,
$$ T_\mathrm{f} = \frac{385 \times 100 + 4186 \times 20}{385 + 4186} \,\unit{°C} = \qty{26.7}{°C} . $$
Với nhôm, thay 385 bằng 897, ta được $T_\mathrm{f} = \qty{34.1}{°C}$. Khối nhôm làm nước nóng lên gấp đôi khối đồng (@fig:cal-mixture). Hai khối có cùng khối lượng và cùng nhiệt độ, nhưng nhiệt dung riêng của nhôm gấp 2,3 lần của đồng. Khi nguội đi, khối nhôm truyền cho nước \qty{59}{kJ}, còn khối đồng chỉ \qty{28}{kJ}. Nếu bạn đoán hai khối làm nước nóng như nhau, bạn đã nhầm nhiệt độ với nhiệt lượng (@sec:cal-misconceptions).

::: figure fig:cal-mixture {fig=t1-04-mixture width=1 interactive=cal-mixture}
Một khối kim loại \qty{1}{kg} ở \qty{100}{°C} thả vào \qty{1}{kg} nước ở \qty{20}{°C}, không mất nhiệt. Khối kim loại (màu đậm) nguội đi và nước (có màu) nóng lên cho đến khi cả hai đạt $T_\mathrm{f}$. (a) Với đồng, nhiệt độ cuối là \qty{26.7}{°C}. (b) Với nhôm, nhiệt độ cuối là \qty{34.1}{°C}. Thang thời gian chỉ là phác họa.
:::

Dùng quy tắc theo chiều ngược lại thì đo được $c$. Thả một khối kim loại có khối lượng $m$ ở nhiệt độ $T_\mathrm{b}$ vào nước có nhiệt dung $C_\mathrm{w}$ ở nhiệt độ $T_\mathrm{w}$, rồi đọc $T_\mathrm{f}$. Nhiệt lượng nước thu vào bằng nhiệt lượng khối kim loại toả ra, nên
$$ c = \frac{C_\mathrm{w}\,(T_\mathrm{f} - T_\mathrm{w})}{m\,(T_\mathrm{b} - T_\mathrm{f})} . $$
Bài thực hành ở @sec:cal-kettle-lab đo $c$ của các đồng xu theo cách này.

## Bình chứa cũng nhận nhiệt

Nước nằm trong một cái cốc, có nhiệt kế và que khuấy nhúng trong đó. Tất cả đều nóng lên cùng với nước, nên nhiệt dung của chúng cộng thêm vào tổng trong @eq:cal-mixture. Người ta hay biểu diễn nhiệt dung $C_\mathrm{cal}$ của bình chứa bằng một *đương lượng nước*. Đó là khối lượng nước $C_\mathrm{cal}/c$ có cùng nhiệt dung với bình. Một cốc nhôm \qty{0.20}{kg} có $C_\mathrm{cal} = \qty{179}{J/K}$, bằng nhiệt dung của \qty{43}{g} nước. So với \qty{200}{g} nước, chiếc cốc như vậy không hề nhỏ. Muốn đo $C_\mathrm{cal}$, hãy rót một lượng nước nóng đã biết khối lượng vào một lượng nước lạnh đã biết khối lượng trong cốc. Sau đó dùng @eq:cal-mixture với ẩn số là $C_\mathrm{cal}$.

::: example ex:cal-tea (Sữa trong trà)
Một chiếc cốc đựng \qty{0.25}{kg} trà ở \qty{85}{°C}. Bạn thêm \qty{0.030}{kg} sữa ở \qty{5}{°C} lấy từ tủ lạnh. Lấy $c = \qty{4186}{J/(kg.K)}$ cho trà và \qty{3930}{J/(kg.K)} cho sữa. (a) Tìm nhiệt độ cuối nếu cốc không nhận nhiệt. (b) Trà được rót vào một cốc sứ \qty{0.30}{kg} ở \qty{20}{°C}, với $c = \qty{850}{J/(kg.K)}$. Tìm nhiệt độ cuối trong trường hợp này.

*Giải.* (a) Nhiệt dung của trà là $0{,}25 \times 4186 = \qty{1046.5}{J/K}$, của sữa là $0{,}030 \times 3930 = \qty{117.9}{J/K}$. Theo @eq:cal-mixture,
$$ T_\mathrm{f} = \frac{1046.5 \times 85 + 117.9 \times 5}{1046.5 + 117.9} \,\unit{°C} = \qty{76.9}{°C} . $$
(b) Cốc thêm vào $0{,}30 \times 850 = \qty{255}{J/K}$ ở \qty{20}{°C}:
$$ T_\mathrm{f} = \frac{1046.5 \times 85 + 117.9 \times 5 + 255 \times 20}{1046.5 + 117.9 + 255} \,\unit{°C} = \qty{66.7}{°C} . $$

*Kiểm tra.* Cả hai đáp số đều nằm giữa \qty{5}{°C} và \qty{85}{°C}, đúng như một giá trị trung bình có trọng số. Chiếc cốc lạnh làm trà mất \qty{10}{K}, nhiều hơn phần sữa gây ra. Vì thế có người tráng ấm bằng nước nóng trước khi pha.
:::

## Bình giữ nhiệt

Một nhiệt lượng kế tốt giữ nhiệt trong những phút mà phép đo kéo dài. Bình giữ nhiệt chân không của James Dewar làm tốt việc này. Bình có hai lớp thành thủy tinh, giữa chúng là chân không, nên không có không khí mang nhiệt qua. Các thành được tráng bạc, nên chúng phản xạ phần lớn nhiệt lượng lẽ ra đi qua dưới dạng bức xạ. Chương 5 bàn về ba cách truyền nhiệt này.

Bình giữ nhiệt làm nhiệt mất đi chậm hơn, nhưng không chặn được hẳn. Một ít nhiệt vẫn len theo thủy tinh ở cổ bình và qua nút, và một ít đi qua dưới dạng bức xạ. Cà phê trong một bình tốt sáng hôm sau vẫn còn nóng, nhưng đã nguội hơn lúc rót vào. Trong phòng thí nghiệm ở trường, một cốc xốp có nắp cũng làm được việc tương tự trong vài phút.

## Hiệu chỉnh do nguội

Trong lúc trộn, nhiệt thoát ra ngoài ngay khi khối kim loại và nước còn đang cân bằng nhiệt độ với nhau. Vì thế số đo cao nhất thấp hơn $T_\mathrm{f}$ của @eq:cal-mixture. Một phép hiệu chỉnh lấy lại được phần lớn lượng mất này. Hãy đọc nhiệt độ mỗi \qty{10}{s} trong vài phút sau khi trộn. Sau đoạn tăng nhanh, nước nguội chậm theo một đường gần thẳng. Kéo dài đường này ngược về thời điểm trộn và đọc nhiệt độ ở đó. Đó là nhiệt độ mà nước sẽ đạt nếu toàn bộ nhiệt lượng truyền ngay một lúc, trước khi kịp thoát ra chút nào.

@fig:cal-cooling cho thấy cái lợi của phép hiệu chỉnh. Dùng số đo cao nhất, \qty{33.2}{°C}, để tìm $c$ của nhôm theo công thức ở trên. Kết quả là \qty{827}{J/(kg.K)}, thấp hơn \qty{8}{\%}. Giá trị đã hiệu chỉnh \qty{34.0}{°C} cho khoảng \qty{890}{J/(kg.K)}, lệch không tới \qty{1}{\%} so với bảng số. Phép hiệu chỉnh cho kết quả tốt khi trộn nhanh còn nguội chậm, như ở đây.

::: figure fig:cal-cooling {fig=t1-04-cooling width=1}
Hiệu chỉnh do nguội, trên một mô hình hỗn hợp trong chiếc cốc bị mất nhiệt. Một khối nhôm \qty{1}{kg} ở \qty{100}{°C} được thả vào \qty{1}{kg} nước ở \qty{20}{°C} lúc $t = \qty{60}{s}$. Số đo cao nhất là \qty{33.2}{°C}. Đường kéo dài ngược từ đoạn nguội chậm cho \qty{34.0}{°C} ở thời điểm trộn. Nếu không mất nhiệt, nước sẽ đạt \qty{34.1}{°C}.
:::

::: check chk:cal-calorimetry
1. Bạn trộn \qty{0.50}{kg} nước ở \qty{80}{°C} với \qty{0.30}{kg} nước ở \qty{20}{°C}. Tìm nhiệt độ cuối.
2. Một khối kim loại \qty{0.20}{kg} ở \qty{100}{°C} được thả vào \qty{0.40}{kg} nước ở \qty{20.0}{°C}. Hỗn hợp có nhiệt độ cuối \qty{23.6}{°C}. Tìm nhiệt dung riêng của kim loại, và cho biết nó có thể là kim loại nào trong @fig:cal-materials.
3. Tìm đương lượng nước của một cốc thép \qty{0.15}{kg}, với $c = \qty{449}{J/(kg.K)}$.
4. Trong @fig:cal-cooling, số đo cao nhất thấp hơn giá trị khi không mất nhiệt. Phép hiệu chỉnh làm giá trị $c$ tìm được cho khối kim loại tăng lên hay giảm đi?
:::
