---
title: Ghi chú
source: content/E2-electronics/06-feedback-and-stability/notes.md
source_hash: "1e472e28"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Các bộ khuếch đại hồi tiếp âm của Harold Black giữ được hệ số khuếch đại, nhưng một số chiếc lại "hát" [@black1934]. Chúng bật ra một âm riêng khi hệ số khuếch đại vòng được nâng lên. Không ai nói trước được chiếc nào sẽ như thế. Năm 1932, Harry Nyquist, một đồng nghiệp của Black trong hệ thống Bell, đưa ra câu trả lời [@nyquist1932]. Ông theo dõi hệ số khuếch đại vòng trên mặt phẳng phức khi tần số chạy từ không tới vô cùng. Ông chỉ ra rằng vòng yên ổn, trừ khi đường cong bao quanh điểm $-1$. Trong những năm 1940, Hendrik Bode, cũng ở Bell Labs, biến phép thử ấy thành độ dự trữ biên độ và độ dự trữ pha. Chương này dùng dạng của ông, đọc trên đồ thị Bode. Điều kiện cho mạch dao động thì có trước đó. Nhà vật lí người Đức Heinrich Barkhausen, giảng dạy ở Dresden, đã viết nó ra cho các mạch đèn điện tử trong cuốn giáo trình về đèn điện tử của ông. Năm 1939, William Hewlett, một sinh viên ở Stanford, viết luận văn về một mạch dao động [@hewlett1939]. Ông dựng nó quanh cái cầu mà Max Wien đã dùng năm 1891 để đo điện dung. Hewlett giữ biên độ của nó ổn định bằng một bóng đèn nhỏ. Cùng David Packard, ông bán nó với tên HP 200A, sản phẩm đầu tiên của công ty họ, làm trong một nhà để xe ở Palo Alto. Xưởng phim Walt Disney mua tám chiếc thuộc một đời máy sau để thử âm thanh cho bộ phim Fantasia. Tiếng rú của micrô thường được gọi là hiệu ứng Larsen. Tên ấy lấy theo nhà vật lí Đan Mạch Søren Absalon Larsen, người đã nghiên cứu nó từ đầu thế kỉ hai mươi.
:::

## Đi tiếp về đâu

Hệ số khuếch đại vòng và độ dự trữ pha trở lại mỗi khi một mạch có hồi tiếp. Nửa sau của chương biến hồi tiếp dương thành một mạch có hai ngưỡng, mạch Schmitt. Nó tạo sóng vuông bằng mạch ấy và bằng bộ định thời 555. Chương 7 dựng một bộ khuếch đại có hệ số khuếch đại 1000 từ hai bộ khuếch đại thuật toán, và độ dự trữ của mỗi tầng quyết định nó có rung hay không. Cũng những ý ấy điều khiển một bộ ổn nhiệt, hệ thống giữ tốc độ của ô tô và mạch ổn áp của một bộ nguồn. Lí thuyết điều khiển, một môn học riêng, bắt đầu từ hệ số khuếch đại vòng của chương này.

Trên bàn thí nghiệm, vòng của @ex:fbk-tia gặp những điện dung mà mô hình bỏ qua. MCP6002 có $\qty{6}{pF}$ từ mỗi đầu vào tới nguồn và $\qty{3}{pF}$ giữa hai đầu vào [@microchip2020mcp6002]. Khi đầu vào kia ở mức tham chiếu, chúng thêm khoảng $\qty{9}{pF}$ vào $C_\mathrm{d}$, và bảng cắm còn thêm vài picôfara nữa. Cực thứ hai hạ từ $\qty{2274}{Hz}$ xuống khoảng $\qty{2.0}{kHz}$, và $C_\mathrm{f}$ tốt nhất tăng từ 3,3 lên khoảng $\qty{3.6}{pF}$.

## Các sách khác

Horowitz và Hill [@horowitz2015, Chương 2] giới thiệu hồi tiếp âm bằng tranzito, rồi về sau trình bày kĩ sự ổn định của các mạch dùng bộ khuếch đại thuật toán và cách bù của chúng [@horowitz2015, Chương 4]. Sedra và Smith [@sedra2015, Chương 11] đưa ra lí thuyết tổng quát về hồi tiếp, với bốn kiểu vòng của một bộ khuếch đại. Hai ông trình bày độ dự trữ biên độ, độ dự trữ pha và cách bù tần số cho một bộ khuếch đại thuật toán. Horowitz và Hill dựng mạch cầu Wien và mạch dao động dịch pha, với các điốt giữ biên độ của chúng [@horowitz2015, Chương 7]. Sedra và Smith cũng làm như vậy [@sedra2015, Chương 18].
