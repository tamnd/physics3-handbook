---
title: Nguyên lí thứ nhất của nhiệt động lực học
source: content/T1-thermal-physics/03-heat-and-work/03-hwk-first-law.md
source_hash: "3363dcf2"
translator: agent
reviewed_by: ""
---

Một khối khí nhận một ít nhiệt lượng, đồng thời một pít-tông thực hiện một ít công lên nó. Nội năng của khí tăng bao nhiêu? Câu trả lời có vẻ hiển nhiên: cộng hai phần lại. Nhưng câu trả lời ấy là một định luật của tự nhiên, và nó cần bằng chứng. Mục này phát biểu định luật, quy ước dấu cho nó, và theo dõi năng lượng của một quả bóng nảy cho tới khi dừng hẳn.

## Công khi không có nhiệt lượng

Bằng chứng đến từ những thí nghiệm ngăn không cho nhiệt lượng đi vào. Bọc hệ trong một thành đoạn nhiệt, để không có nhiệt lượng nào qua biên. Rồi thực hiện công lên hệ theo cách nào tùy ý, và quan sát trạng thái của hệ thay đổi ra sao.

::: experiment xp:hwk-joule-materials (Thí nghiệm của Joule với nước, thủy ngân và sắt)
Joule cho nước vào một bình kín ít để nhiệt lọt qua, và dùng các quả nặng rơi để quay một cánh guồng trong đó. Ông đo công của các quả nặng và độ tăng nhiệt độ, có hiệu chỉnh nhỏ cho phần nhiệt lượng thất thoát. Sau đó ông làm lại với thủy ngân thay cho nước. Trong loạt thứ ba, ông cho hai vòng gang cọ xát vào nhau trong thủy ngân. Với mỗi cách, ông tìm công cần để làm nóng thêm một đơn vị. Các giá trị từ cánh guồng trong nước, cánh guồng trong thủy ngân và các vòng gang khớp nhau tới dưới \qty{1}{\%} [@joule1850].
:::

Joule và những người khác còn dùng dòng điện và sự nén khí, và cũng được cùng kết quả. Cách thực hiện công không quan trọng. Chỉ có trạng thái đầu và trạng thái cuối là đáng kể. Đưa một hệ từ trạng thái này sang trạng thái khác bên trong một thành đoạn nhiệt, thì mọi con đường đều cần cùng một công.

Điều đó cho phép ta đo nội năng ở @sec:hwk-internal-energy. Khi không có nhiệt lượng, độ biến thiên nội năng bằng công thực hiện lên hệ, $\Delta U = W$. Vì công này không phụ thuộc con đường, $U$ chỉ phụ thuộc trạng thái.

## Định luật

Bây giờ để nhiệt lượng cũng đi qua biên. Nội năng thay đổi theo công, và cả theo nhiệt lượng. Ta đã gặp kiểu tính sổ này. Trong M1, năng lượng của một hệ thay đổi bằng công mà các lực bên ngoài thực hiện lên hệ. Nhiệt động lực học thêm một đường vào nữa.

::: law law:hwk-first (Nguyên lí thứ nhất của nhiệt động lực học) {evidence=xp:hwk-joule-materials}
**Nguyên lí thứ nhất của nhiệt động lực học**: nội năng của một hệ thay đổi bằng nhiệt lượng truyền cho hệ cộng với công thực hiện lên hệ,
$$ \Delta U = Q + W . $$ {#eq:hwk-first-law}
:::

Ở đây $Q$ là nhiệt lượng đi vào hệ và $W$ là công mà môi trường xung quanh thực hiện lên hệ, như ở @sec:hwk-heat-and-work. Cả hai đều có thể âm. Nhiệt lượng rời khỏi hệ làm $Q$ âm. Công mà hệ thực hiện lên môi trường xung quanh, như khi khí đẩy pít-tông ra, làm $W$ âm. Với các dấu này, mọi đường vào đều mang dấu cộng. Đây là lựa chọn của Schroeder [@schroeder2000, Section 1.4], và toàn bộ T1 giữ nguyên lựa chọn đó.

Nhiều sách về động cơ chọn cách ngược lại. Họ tính công $W_{\text{by}}$ mà hệ thực hiện lên môi trường xung quanh, vì động cơ có mặt là để sinh công. Khi đó $W_{\text{by}} = -W$, và định luật được viết $\Delta U = Q - W_{\text{by}}$. Vật lí vẫn như nhau, nên trước khi dùng một công thức từ sách khác, hãy xem nó dùng công nào.

::: example ex:hwk-gas-accounts (Sổ năng lượng của một khối khí)
(a) Một khối khí nhận \qty{500}{J} nhiệt lượng trong khi pít-tông thực hiện \qty{200}{J} công lên nó. Tìm độ biến thiên nội năng. (b) Cũng khối khí ấy nhận \qty{500}{J} nhiệt lượng và đẩy pít-tông ra, thực hiện \qty{200}{J} công lên pít-tông. Tìm lại độ biến thiên nội năng. (c) Khối khí ở (b) là \qty{1.0}{mol} khí lí tưởng đơn nguyên tử. Tìm độ biến thiên nhiệt độ.

*Giải.* (a) Cả hai đường đều đưa năng lượng vào, nên $Q = \qty{500}{J}$, $W = \qty{200}{J}$, và
$$ \Delta U = \qty{500}{J} + \qty{200}{J} = \qty{700}{J} . $$
(b) Giờ khí thực hiện công, nên $W = \qty{-200}{J}$ và $\Delta U = \qty{500}{J} - \qty{200}{J} = \qty{300}{J}$. (c) Với khí lí tưởng đơn nguyên tử $U = \tfrac{3}{2} nRT$, nên
$$ \Delta T = \frac{2\,\Delta U}{3nR} = \frac{2 \times \qty{300}{J}}{3 \times \qty{1.0}{mol} \times \qty{8.314}{J/(mol.K)}} = \qty{24}{K} . $$

*Kiểm tra.* Ở (b), một phần nhiệt lượng lại đi ra dưới dạng công, nên khí nóng lên ít hơn ở (a). Đơn vị ở (c) rút gọn về kelvin.
:::

## Không có động cơ nào cho không

Suốt nhiều thế kỉ, các nhà phát minh tìm cách chế tạo một cỗ máy chạy mãi và sinh công mà không cần nhiên liệu. Một thiết bị như vậy là *động cơ vĩnh cửu loại một*. Nguyên lí thứ nhất cho thấy vì sao mọi cỗ máy như thế đều thất bại.

Cỗ máy chạy mãi phải hoạt động theo chu trình. Cuối mỗi vòng, nó trở về đúng trạng thái lúc bắt đầu, nên nội năng như cũ, và $\Delta U = 0$. Nguyên lí thứ nhất khi đó cho $Q + W = 0$. Công mà máy sinh ra trong một vòng là $-W$, và nó bằng $Q$, nhiệt lượng máy nhận vào. Không có nhiệt lượng, không có nhiên liệu để đốt, thì máy không sinh được chút công nào. Mỗi jun mà động cơ đưa ra đều phải đi vào từ đâu đó.

Đến nay vẫn có người tuyên bố chế tạo được những cỗ máy như vậy, và cỗ máy nào đem ra thử cũng đều thất bại.

## Quả bóng nảy

Nguyên lí thứ nhất còn cho biết năng lượng đi đâu khi chuyển động dường như biến mất. Thả một quả bóng tennis \qty{57}{g} từ độ cao \qty{1.00}{m} xuống sàn cứng. Nó nảy lên khoảng \qty{0.55}{m}, rồi \qty{0.30}{m}, và sau vài lần nảy nữa thì nằm yên.

Lấy hệ gồm quả bóng, sàn, không khí và Trái Đất. Trong thời gian rơi ngắn ngủi, không có nhiệt lượng nào qua biên, và không có gì bên ngoài thực hiện công lên hệ. Vậy theo nguyên lí thứ nhất, năng lượng toàn phần của hệ giữ nguyên. Thế năng hấp dẫn lúc đầu là $mgh = \qty{0.559}{J}$. Ở mỗi thời điểm, năng lượng này chia vào ba khoản (@fig:hwk-ball). Đó là động năng của quả bóng, thế năng của nó, và nội năng của quả bóng, sàn và không khí.

::: figure fig:hwk-ball {fig=t1-03-ball width=1}
Sổ năng lượng của quả bóng tennis \qty{57}{g} thả từ \qty{1.00}{m}, sau mỗi lần nảy giữ lại \qty{55}{\%} độ cao. Mỗi cột cho thấy động năng, thế năng và phần nội năng mà quả bóng, sàn và không khí nhận thêm. Tổng luôn giữ ở \qty{0.559}{J}.
:::

Mỗi lần nảy, quả bóng bị bẹp lại, và nó không bật ra mạnh bằng lúc bị ép vào. Cao su và sàn ấm lên một chút, và một phần năng lượng đi ra dưới dạng âm thanh. Âm thanh tắt dần trong không khí và cũng thành nội năng ở đó. Cuối cùng quả bóng nằm yên trên sàn, và toàn bộ \qty{0.559}{J} đã thành nội năng. Nó chỉ làm quả bóng ấm lên một lượng rất nhỏ. Vì sao phần năng lượng đó không bao giờ tự gom lại và hất quả bóng lên là câu hỏi của Chương 7.

## Ai tìm ra định luật

Nguyên lí thứ nhất ra đời từ công việc của nhiều người trong vài năm. Năm 1842, Julius Robert Mayer, một bác sĩ người Đức, lập luận rằng nhiệt và chuyển động biến đổi qua lại theo một tỉ lệ cố định [@mayer1842]. Từ số liệu về sự nung nóng không khí, ông tìm ra rằng một vật nặng rơi khoảng \qty{365}{m} có thể làm một lượng nước cùng trọng lượng nóng thêm \qty{1}{K}. Tức là \qty{3.6}{kJ} cho mỗi kilôgam và mỗi kelvin, thấp hơn giá trị ngày nay khoảng \qty{14}{\%}, vì số liệu về không khí thời đó chưa tốt.

Từ năm 1843, James Prescott Joule đo cùng tỉ lệ đó trong phòng thí nghiệm. Ông dùng dòng điện, sự nén không khí, và từ năm 1845, cánh guồng [@joule1845]. Bản báo cáo đầy đủ năm 1850 của ông cho một giá trị lệch giá trị ngày nay không quá \qty{0.7}{\%} [@joule1850].

Năm 1847, Hermann Helmholtz, khi đó là một bác sĩ quân y trẻ, đọc một bài báo trước Hội Vật lí Berlin [@helmholtz1847]. Ông chỉ ra rằng có một đại lượng được bảo toàn xuyên suốt cơ học, nhiệt, điện và từ. Ông gọi nó là Kraft, tiếng Đức nghĩa là lực, nhưng đó chính là cái mà ngày nay ta gọi là năng lượng.

::: check chk:hwk-first-law
1. Một khối khí nhận \qty{800}{J} nhiệt lượng và thực hiện \qty{300}{J} công lên pít-tông. Nội năng của khí biến thiên bao nhiêu?
2. Pít-tông thực hiện \qty{150}{J} công lên một khối khí lí tưởng trong khi khí truyền \qty{150}{J} nhiệt lượng ra môi trường xung quanh. Nội năng và nhiệt độ của khí thay đổi thế nào?
3. Một nhà phát minh trình bày một cỗ máy kín chạy theo chu trình, không nhận nhiệt lượng và sinh \qty{50}{J} công mỗi vòng. Cỗ máy vi phạm định luật nào, và vi phạm thế nào?
4. Một cuốn sách về động cơ viết $\Delta U = Q - W$. $W$ trong sách đó nghĩa là gì? Sách đó sẽ cho công ở câu 1 giá trị bao nhiêu?
5. Trên @fig:hwk-ball, quả bóng rơi từ \qty{1.00}{m} và nảy lên \qty{0.55}{m}. Lần nảy đầu tiên tạo ra bao nhiêu nội năng?
:::
