---
title: Nhiễu
source: content/E2-electronics/07-noise/index.md
source_hash: "2d6fd474"
translator: agent
reviewed_by: ""
---

::: figure fig:nse-opening {fig=e2-07-opening width=1}
Một bộ khuếch đại mà ở đầu vào chỉ có một điện trở. (a) Một điện trở $\qty{1}{MΩ}$ ở nhiệt độ phòng, đặt ở đầu vào của một bộ khuếch đại có hệ số khuếch đại 1000 và dải tần từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$. (b) Đầu ra của nó trong $\qty{5}{ms}$, mô phỏng: một hiệu điện thế lởm chởm, không theo khuôn mẫu nào, $\qty{18}{mV}$ hiệu dụng. Chia cho hệ số khuếch đại, đó là $\qty{18}{\mu V}$ ở đầu vào, tức hiệu điện thế của chính điện trở.
:::

Hãy vặn to âm lượng của một bộ khuếch đại khi không có nhạc, và áp tai gần loa. Bạn nghe một tiếng xì khẽ, như hơi nước từ một ấm đun ở xa. Vặn nhỏ âm lượng, tiếng xì nhỏ dần. Một phần tiếng xì đến từ các tranzito của bộ khuếch đại. Một phần đến từ thứ trông vô hại hơn nhiều: các điện trở.

@fig:nse-opening cho thấy hiệu ứng ở dạng rõ nhất. Một điện trở $\qty{1}{MΩ}$ nằm ở đầu vào của một bộ khuếch đại có hệ số khuếch đại 1000, và không nối gì khác. Không có pin và không có tín hiệu nào điều khiển nó. Thế mà đầu ra là một hiệu điện thế lởm chởm $\qty{18}{mV}$ hiệu dụng. Đầu vào mang $\qty{18}{\mu V}$, và điện trở tạo ra nó.

Năm 1927, John B. Johnson ở Phòng thí nghiệm Điện thoại Bell tìm ra nó đến từ đâu [@johnson1928]. Các kĩ thuật viên đã biết rằng tiếng xì của một bộ khuếch đại tăng theo điện trở ở đầu vào của nó. Johnson thay đổi điện trở, vật liệu và nhiệt độ của nó. Ông tìm thấy một bình phương trung bình của hiệu điện thế tỉ lệ với điện trở và với nhiệt độ tuyệt đối, như nhau cho một sợi than, một dây kim loại hay một ống nước muối. Cũng năm ấy, Harry Nyquist giải thích nó bằng chuyển động nhiệt của các electron [@nyquist1928]. Tiếng xì của một điện trở là nhiệt độ của nó, được làm cho nghe thấy.

Điều đó đặt một mức sàn dưới mọi phép đo. Một cảm biến cho tín hiệu qua một điện trở nào đó, và điện trở ấy có một nhiệt độ. Vậy câu hỏi của chương này là: tín hiệu nhỏ nhất mà bạn đo được là bao nhiêu?

Trước hết chương mô tả nhiễu bằng giá trị hiệu dụng và bằng mật độ phổ của nó, tức nhiễu trong mỗi héc của dải tần. Sau đó chương tìm nhiễu của một điện trở, $\sqrt{4k_\mathrm{B}TR\,\Delta f}$, và nhiễu của một dòng điện gồm các điện tích riêng lẻ, $\sqrt{2eI\,\Delta f}$. Hai loại nữa không có công thức đơn giản: một nhiễu tăng dần về phía tần số thấp, và tiếng ù của lưới điện. Nửa sau của chương đọc nhiễu của một bộ khuếch đại từ bảng dữ liệu của nó. Rồi chương đo hằng số Boltzmann bằng các điện trở và điện tích của electron bằng ánh sáng.

Chương dùng giá trị hiệu dụng ở E1, phổ và card âm thanh ở Chương 2. Từ Chương 3, nó lấy điốt quang làm nguồn dòng, và từ Chương 5 lấy bộ khuếch đại thuật toán.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả nhiễu bằng giá trị hiệu dụng và mật độ phổ của nó, và cộng các nhiễu không phụ thuộc vào nhau;
- tìm băng thông nhiễu của một bộ lọc, và nhiễu hiệu dụng đi qua nó;
- dùng nhiễu Johnson $\sqrt{4k_\mathrm{B}TR\,\Delta f}$ của một điện trở và nhiễu bắn $\sqrt{2eI\,\Delta f}$ của một dòng điện;
- nhận ra nhiễu $1/f$ và tiếng ù, và phân biệt chúng với nhiễu trắng trên một phổ;
- tìm nhiễu của một bộ khuếch đại từ bảng dữ liệu của nó, và hệ số nhiễu của nó;
- đo nhiễu Johnson của các điện trở ở nhiệt độ phòng và trong nước đá, và tìm $k_\mathrm{B}$ với sai số trong 10 %;
- đo nhiễu bắn của dòng điện qua một điốt quang, và ước lượng $e$.

## Bạn đã sẵn sàng chưa?

Chương này dùng giá trị hiệu dụng, tần số gãy của một bộ lọc RC và card âm thanh làm dụng cụ đo. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:sig-signals, @sec:sig-frequency-response và @sec:sig-sound-card.

::: check chk:nse-ready
1. Một hình sin biên độ $\qty{1.0}{V}$ đặt trên $\qty{10}{kΩ}$. Tìm giá trị hiệu dụng của nó và công suất trung bình trên điện trở.
2. Tìm tần số gãy của một bộ lọc thông thấp gồm $\qty{10}{kΩ}$ và $\qty{10}{nF}$. Ở tần số gấp mười lần tần số gãy, nó làm độ lớn của một hình sin giảm đi bao nhiêu lần?
3. Một card âm thanh lấy 48 000 mẫu mỗi giây. Nó ghi được một hình sin tới tần số nào? Một bản ghi $\qty{2}{s}$ có bao nhiêu mẫu?
4. Một bộ khuếch đại không đảo có $R_2 = \qty{100}{kΩ}$ và $R_1 = \qty{1.0}{kΩ}$. Tìm hệ số khuếch đại của nó. Với $\qty{18}{\mu V}$ ở đầu vào, đầu ra là bao nhiêu?
:::

## Dự đoán

::: figure fig:nse-predict {fig=e2-07-predict width=0.8}
Một điện trở $\qty{10}{kΩ}$ nằm trên bàn ở $\qty{20}{°C}$, không nối với gì. Một vôn kế lí tưởng chỉ cho qua một dải $\qty{1}{Hz}$ được mắc giữa hai chân của nó. Nó chỉ hiệu điện thế hiệu dụng bao nhiêu: khoảng $\qty{13}{pV}$, $\qty{13}{nV}$, $\qty{13}{\mu V}$ hay $\qty{13}{mV}$?
:::

Trước khi đọc tiếp, hãy nhìn @fig:nse-predict. Một điện trở $\qty{10}{kΩ}$ nằm trên bàn ở nhiệt độ phòng. Một đồng hồ lí tưởng mắc vào nó chỉ cho qua một dải rộng $\qty{1}{Hz}$ và đọc hiệu điện thế hiệu dụng trong dải đó. Đáp số là một trong bốn con số, mỗi số gấp nghìn lần số trước. Hãy chọn một số và viết ra một lí do. Rồi hãy nghĩ xem điều gì xảy ra với một dải $\qty{10}{kHz}$, rộng gấp mười nghìn lần. Số chỉ tăng mười nghìn lần, một trăm lần, hay không tăng chút nào? @ex:nse-ten-kilohm cho câu trả lời.
