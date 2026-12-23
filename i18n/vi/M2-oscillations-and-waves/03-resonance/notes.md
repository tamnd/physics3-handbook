---
title: Ghi chú
source: content/M2-oscillations-and-waves/03-resonance/notes.md
source_hash: "63a26eba"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Galileo mô tả hiện tượng cộng hưởng trong Ngày thứ nhất của cuốn Hai khoa học mới năm 1638 [@galilei1914]. Ông viết rằng một con lắc nặng đang đứng yên có thể được làm cho dao động chỉ nhờ những hơi thổi, nếu các hơi thổi được lặp lại theo đúng nhịp dao động của chính con lắc. Một hơi thổi sai lúc sẽ lấy đi chuyển động mà các hơi thổi trước đã truyền cho nó. Trong cùng đoạn văn đó, ông giải thích vì sao một dây đàn làm một dây khác cùng cao độ ngân lên, và vì sao một chiếc li thủy tinh hát lên khi một ngón tay ướt miết quanh miệng li. Phần toán của dao động tử cưỡng bức ra đời hai thế kỉ sau. Rayleigh, trong cuốn Theory of Sound năm 1877, đã giải các dao động cưỡng bức của một hệ có tắt dần và đưa ra đường cong đáp ứng cùng độ trễ của nó đi qua $90^\circ$ tại cộng hưởng [@rayleigh1877]. Các kĩ sư vô tuyến đầu thế kỉ hai mươi đo độ nhọn của một mạch điều hưởng bằng độ rộng của nó, và đặt tên cho tỉ số đó là $Q$.

Sự đung đưa của cầu Thiên niên kỉ không phải là lần đầu tiên. Các kĩ sư tìm ra những trường hợp trước đó khi họ tìm kiếm [@dallard2001]. Một đám đông lớn xem đua thuyền năm 1977 đã làm cầu treo Groves ở Chester đung đưa. Năm 1975, từ 2000 tới 4000 người biểu tình trên phần phía bắc của cầu đường bộ Auckland Harbour, một dầm hộp thép dài 190 m, đã làm nó đung đưa ở $\qty{0.67}{Hz}$. Không báo cáo nào trước đó đo lực của người đi bộ. Các phép thử trên cầu Thiên niên kỉ năm 2000 cho phép đo đầu tiên như vậy, hệ số cản $b_\mathrm{w}$ mang dấu ngược. Năm 2005, Strogatz và các cộng sự mô hình hóa người đi bộ như các dao động tử dần dần vào cùng nhịp [@strogatz2005], và năm 2017, Belykh và các cộng sự chỉ ra rằng chỉ riêng việc giữ thăng bằng đã có thể khởi động sự đung đưa [@belykh2017]. Sự sụp đổ của cầu Tacoma Narrows năm 1940 từ lâu được kể như một trường hợp cộng hưởng với các xoáy của gió. Năm 1991, Billah và Scanlan chỉ ra rằng các tần số không khớp nhau và nguyên nhân là sự rung lắc khí đàn hồi [@billah1991].
:::

## Đi tiếp về đâu

E1, Chương 11, đặt một điện áp xoay chiều vào một điện trở, một cuộn dây và một tụ điện mắc nối tiếp. Phương trình là phương trình của chương này, với điện tích thay cho vị trí, và độ rộng cộng hưởng của nó là $R/L = \omega_0/Q$; một bộ dò đài là một dao động tử cưỡng bức có $Q$ cao. Chương 4 ghép hai dao động tử, và khi đó một lực cưỡng bức gây ra hai cộng hưởng, mỗi cộng hưởng ở một mode chuẩn. Một bộ giảm chấn khối lượng điều hưởng là một cặp như vậy. Các dây đàn và cột khí của các chương sau có một cộng hưởng ở mỗi mode của chúng, nên một nhạc cụ đáp lại cả một dãy tần số. Phân tích Fourier của Chương 9 cho thấy sự đánh đổi giữa độ rộng và thời gian, @eq:rsn-width-time, đúng với mọi tín hiệu. Trong vật lí lượng tử, một nguyên tử hấp thụ ánh sáng trong một vạch có dạng đường Lorentz của @eq:rsn-lorentzian, và độ rộng của vạch là tốc độ phân rã của nguyên tử ở trạng thái kích thích. Chụp cộng hưởng từ cưỡng bức các spin của proton ở tần số riêng của chúng trong một từ trường, và đọc đáp ứng của chúng.

## Các sách khác

French, Vibrations and Waves, Chương 4, trình bày dao động cưỡng bức và cộng hưởng bằng biên độ phức, và đưa ra các đường cong đo được của những dao động tử thực [@french1971waves]. Bộ Feynman Lectures on Physics, Tập I, Chương 23, trình bày cộng hưởng theo cùng cách, với nhiều ví dụ từ cơ học, mạch điện và nguyên tử [@feynman1963]. Billah và Scanlan giải thích vì sao cầu Tacoma Narrows không phải là một trường hợp cộng hưởng đơn giản, và các sách giáo khoa đã hiểu sai thế nào [@billah1991]. Dallard và cộng sự kể câu chuyện về cầu Thiên niên kỉ từ phía các kĩ sư, với các phép thử trên cầu và các bộ giảm chấn đã khắc phục nó [@dallard2001]. Blaauwgeers và cộng sự đo cộng hưởng của các âm thoa thạch anh trong chân không, trong không khí và trong heli lỏng [@blaauwgeers2007]. Den Hartog, Mechanical Vibrations, trình bày sự cách li rung động và bộ giảm chấn khối lượng điều hưởng, và tìm cách điều hưởng và sự tắt dần tốt nhất của bộ giảm chấn khối lượng [@denhartog1956]. Strogatz và các cộng sự đưa ra mô hình những người đi bộ dần dần vào cùng nhịp trên một mặt cầu đang đung đưa [@strogatz2005], và Belykh và các cộng sự so sánh nó với các mô hình giữ thăng bằng của người đi bộ [@belykh2017]. Chen và các cộng sự báo cáo chuyển động của Taipei 101 và bộ giảm chấn khối lượng của nó trong một cơn bão [@chen2016].
