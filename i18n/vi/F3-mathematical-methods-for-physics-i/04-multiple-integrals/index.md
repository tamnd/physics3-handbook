---
title: Tích phân bội
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/index.md
source_hash: "57bce84e"
translator: agent
reviewed_by: ""
---

::: figure fig:mul-opening {fig=f3-04-opening width=1}
(a) Một đĩa tròn và một vành tròn có cùng khối lượng $M$ và cùng bán kính $R$ lăn không vận tốc đầu xuống một con dốc $10^\circ$. Khi đĩa đã lăn được \qty{2.00}{m}, sau \qty{1.88}{s}, vành mới lăn được \qty{1.50}{m}. (b) Khối lượng nằm ở đâu: khối lượng trong một vành mỏng bán kính $r$ và bề rộng $\mathrm{d}r$, chia cho $M\,\mathrm{d}r/R$, theo $r/R$. Với đĩa, nó tăng tỉ lệ với $r$ (đường nét liền); với vành, toàn bộ khối lượng ở $r = R$ (vạch màu nhấn).
:::

Đặt một đồng xu và một chiếc nhẫn có cùng khối lượng và cùng kích thước lên một cuốn sách nghiêng, rồi thả chúng cùng lúc. Đồng xu thắng. Thử lại với một lon súp đầy và một lon rỗng, hay với một đĩa gỗ đặc và một vành tròn cắt từ cùng tấm ván: vật đầy luôn đến trước. @fig:mul-opening cho thấy cuộc đua trên một con dốc $10^\circ$. Khi đĩa đến cuối dốc, cách điểm xuất phát \qty{2.00}{m}, vành mới lăn được \qty{1.50}{m}, ba phần tư quãng đường. Hai vật có cùng khối lượng, cùng bán kính và cùng thành phần trọng lượng dọc theo dốc. Điều khác nhau duy nhất là khối lượng của chúng nằm ở đâu.

Một vật lăn không chỉ tiến tới mà còn phải bắt đầu quay. Mức độ khó quay của nó là mômen quán tính, $I = \int r^2\,\mathrm{d}m$, tổng của từng mẩu khối lượng nhân với bình phương khoảng cách của nó đến trục. Trong một vành tròn, toàn bộ khối lượng nằm ở mép, ở khoảng cách $R$, nên $I = MR^2$ mà không cần tính gì. Trong một đĩa đồng chất, khối lượng trải trên một mặt, và mỗi mẩu nhỏ có khoảng cách riêng đến trục. Để cộng các mẩu này, bạn cần một tích phân trên một diện tích: một tích phân kép. Đối với trục đi qua tâm và vuông góc với đĩa, kết quả là $I = \tfrac12 MR^2$, bằng một nửa của vành. @sec:mul-cylindrical-spherical cho thấy chính một nửa này quyết định cuộc đua.

Chương này mở rộng các tích phân của Chương 3 từ một đường sang một mặt và một khối. Phương pháp vẫn như cũ: cắt vật thành các phần tử nhỏ, viết khối lượng của một phần tử, rồi cộng lại. Cái mới là hình dạng của phần tử. Trên một tấm phẳng theo $x$ và $y$, nó là một hình chữ nhật nhỏ, và diện tích của nó là $\mathrm{d}x\,\mathrm{d}y$. Trên một đĩa, nó là một mẩu nhỏ của một vành, và diện tích của nó là $r\,\mathrm{d}r\,\mathrm{d}\varphi$. Trong một quả cầu, nó là một mẩu nhỏ của một vỏ cầu, và thể tích của nó là $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Ta đọc được mỗi thừa số này, $r$ và $r^2\sin\theta$, từ hình vẽ của phần tử, và @sec:mul-jacobian tìm tất cả từ một quy tắc duy nhất.

Chương kết thúc ở bên trong Trái Đất. Sóng địa chấn cho biết khối lượng riêng của Trái Đất ở mỗi độ sâu, từ \qty{1020}{kg/m^3} trong đại dương đến hơn \qty{13000}{kg/m^3} ở tâm. Một tích phân bội ba trên phân bố đó cho khối lượng của Trái Đất chính xác đến 0,02 phần trăm, và mômen quán tính của nó, $0{,}3308\,MR^2$. Với một quả cầu đồng chất, con số này là $0{,}4\,MR^2$. Đi theo một con đường khác, từ sự quay chậm của trục Trái Đất và quỹ đạo của các vệ tinh, ta được $0{,}3307\,MR^2$. Sự phù hợp này cho bạn biết khối lượng Trái Đất dồn về phía tâm, trong một nhân đặc.

Phần toán học đằng sau chương này nằm trong Math 3.0. Tích phân bội và định lí Fubini ở math3:N2, Chương 10, phép đổi biến ở Chương 11, và định thức của các đạo hàm riêng ở Chương 4. Ở đây mỗi tích phân bắt đầu từ một vật có khối lượng. Trong bài thực hành, bạn cắt một hình từ bìa cứng, treo nó lần lượt ở ba lỗ, và so sánh điểm cắt nhau của ba dây dọi với một tích phân kép tính trên giấy kẻ ô.

## Mục tiêu

Sau chương này, bạn có thể:

- thiết lập một tích phân kép hoặc bội ba cho một khối lượng, một khối tâm hay một mômen quán tính, và vẽ phần tử mà nó cộng;
- chọn thứ tự lấy tích phân, và tìm các cận phụ thuộc vào biến ngoài;
- chọn tọa độ phù hợp với tính đối xứng của một vật: Descartes, cực, trụ hoặc cầu;
- suy ra các thừa số $r$, $s$ và $r^2\sin\theta$ của các phần tử từ các cạnh của chúng, và thừa số của một phép đổi tọa độ bất kì từ một định thức;
- tính khối lượng và mômen quán tính của Trái Đất từ phân bố khối lượng riêng của nó, và hiểu giá trị đo được $0{,}3307\,MR^2$;
- tìm khối tâm của một hình bìa cứng bằng cách treo nó, và so sánh với một tích phân kép.

## Bạn đã sẵn sàng chưa?

Chương này dùng các tích phân một biến của Chương 3, tích có hướng của Chương 1, và diện tích, thể tích của hình học phổ thông. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của chương hoặc của toán phổ thông được nêu sau câu hỏi.

::: check chk:mul-ready
1. Tìm $\int_0^1 x^4\,\mathrm{d}x$ và $\int_0^\pi \sin\theta\,\mathrm{d}\theta$. (giải tích phổ thông)
2. Tìm $\int_0^1 x\,e^{-x^2}\,\mathrm{d}x$ bằng phép đổi biến $u = x^2$. (Chương 3)
3. Một thanh dài \qty{2.0}{m} có khối lượng trên một đơn vị dài tăng đều từ \qty{1.0}{kg/m} ở một đầu đến \qty{3.0}{kg/m} ở đầu kia. Tìm khối lượng của nó, và khoảng cách từ khối tâm của nó đến đầu nhẹ. (Chương 3)
4. Một khối lượng \qty{0.20}{kg} nằm cách một trục \qty{0.50}{m}, và một khối lượng \qty{0.30}{kg} nằm cách trục đó \qty{0.20}{m}. Tìm mômen quán tính của cặp này, tổng của $m r^2$. (vật lí phổ thông, chuyển động quay)
5. Tìm diện tích của một tam giác vuông có hai cạnh góc vuông \qty{0.20}{m} và \qty{0.10}{m}, và thể tích của một hình nón có đáy bán kính \qty{0.10}{m} và chiều cao \qty{0.30}{m}. (hình học phổ thông)
6. Hai cạnh của một hình bình hành là $(3, 0, 0)$ và $(1, 2, 0)$, tính bằng mét. Tìm diện tích của nó bằng tích có hướng. (Chương 1)
:::

## Dự đoán

::: figure fig:mul-predict {fig=f3-04-predict width=1}
Bốn vật có cùng khối lượng và cùng bán kính ở đỉnh một con dốc: một vành tròn, một đĩa tròn, một vỏ cầu mỏng và một quả cầu đặc. Chúng được thả cùng lúc và lăn không trượt.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho các câu hỏi sau về @fig:mul-predict. Bốn vật đến chân dốc theo thứ tự nào? Quả cầu có thắng đĩa không, và vỏ cầu có thắng vành không? Nếu vành có khối lượng gấp đôi các vật khác, nó có đến sớm hơn không? Nếu đĩa có bán kính gấp đôi, nó có đến muộn hơn không? @sec:mul-cylindrical-spherical cho các câu trả lời.
