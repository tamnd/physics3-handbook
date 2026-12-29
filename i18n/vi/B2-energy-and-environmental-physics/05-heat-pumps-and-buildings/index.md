---
title: Bơm nhiệt và nhà ở
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/index.md
source_hash: "6a468d57"
translator: agent
reviewed_by: ""
---

::: figure fig:bld-opening {fig=b2-05-opening width=1}
Các dòng năng lượng của một máy điều hòa hai cụm $\qty{3.5}{kW}$ ở điểm định mức, với phòng ở $\qty{27}{°C}$ và đường phố ở $\qty{35}{°C}$. Các số liệu lấy từ bảng của nhà sản xuất [@daikin2024, p. 19]. Dàn lạnh lấy $\qty{3.52}{kW}$ nhiệt từ không khí của phòng. Dàn nóng nhận $\qty{0.96}{kW}$ điện và trao $\qty{4.48}{kW}$ nhiệt cho đường phố. Hai ống nối giữa hai cụm dẫn môi chất lạnh. Hình không theo tỉ lệ.
:::

Ngày 24 tháng 6 năm 2026, cái nóng phủ lên miền Bắc Việt Nam suốt ngày đêm. Lúc 22:15, lưới điện miền Bắc tải $\qty{30209}{MW}$, một kỉ lục [@thao2026]. Khi đó văn phòng và phần lớn nhà máy đã nghỉ, và mọi người đã ở nhà, nhiều người đang ngủ trong những phòng ngủ có máy lạnh. Việt Nam có khoảng 23 đến 25 triệu máy điều hòa phòng, dùng 6 đến 10 phần trăm điện năng của cả nước trong một năm. Ở nhiều nước Đông Nam Á, việc làm mát đã chiếm 20 đến 30 phần trăm phụ tải đỉnh [@nguyen2026, pp. 9, 12].

@fig:bld-opening cho thấy một máy như thế làm gì ở điểm định mức. Nó nhận $\qty{0.96}{kW}$ điện và chuyển $\qty{3.52}{kW}$ nhiệt ra khỏi phòng. Lượng đó gấp hơn ba lần rưỡi năng lượng nó dùng. Thế nhưng không có năng lượng nào được tạo ra. Máy chuyển nhiệt từ một căn phòng mát ra một đường phố nóng, và đường phố nhận cả nhiệt của phòng lẫn điện năng, tổng cộng $\qty{4.48}{kW}$. Chương 9 của T1 đã chỉ ra cách một bơm nhiệt làm điều này và đặt giới hạn cho nó (T1, @eq:frg-hp-limit). Chương này áp dụng vật lí đó cho máy điều hòa của một gia đình, rồi cho các bức tường bao quanh nó.

Ta bắt đầu với giới hạn cho một căn phòng và một đường phố, và với khoảng chênh lớn hơn mà các dàn của một máy thật phải vượt qua. Mục 2 theo một máy qua cả một mùa với thời tiết và tải thay đổi, và đọc nhãn năng lượng tóm cả mùa vào một con số. Mục 3 tìm nhiệt đi vào qua tường, cửa sổ và mái, tức lượng nhiệt mà máy sau đó phải bơm ra. Mục 4 cộng nhiệt của cả một ngôi nhà trong một năm, và Mục 5 hỏi thay đổi nào tiết kiệm được nhiều nhất. Mục 6 đo nhiệt rò vào một thùng giữ lạnh.

## Mục tiêu

Sau chương này bạn có thể:

- dùng các hệ số hiệu năng của T1 cho làm lạnh và sưởi ấm, và so sánh máy thật với giới hạn Carnot của không khí và với giới hạn của các dàn của nó;
- đọc công suất lạnh và công suất điện của một máy điều hòa từ bảng của nhà sản xuất, và nói vì sao cả hai thay đổi theo nhiệt độ ngoài trời;
- tính một hệ số hiệu quả theo mùa như một trung bình có trọng số theo các giờ của một mùa, và đọc CSPF của TCVN 7830:2021 cùng SEER và SCOP của một nhãn châu Âu;
- tìm điện năng của một mùa từ nhãn;
- tính hệ số truyền nhiệt U của một bức tường, một cửa sổ và một mái từ các lớp của nó, với nhiệt trở bề mặt của tiêu chuẩn;
- tìm nhiệt độ không khí-mặt trời của một mái dưới nắng, và nói một mái trắng tiết kiệm được gì.

## Bạn đã sẵn sàng chưa?

Chương này dùng tủ lạnh và bơm nhiệt của T1, Chương 9, các giới hạn Carnot của T1, Chương 7, và sự dẫn nhiệt của T1, Chương 5. Bạn hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn đọc lại phần được ghi sau câu đó.

::: check chk:bld-ready
1. Một tủ lạnh nhận $\qty{100}{W}$ điện và lấy $\qty{150}{W}$ nhiệt từ bên trong nó. Tìm $K_\mathrm{fr}$. (T1, @eq:frg-cop)
2. Cũng máy đó chạy như một bơm nhiệt. Tìm $K_\mathrm{hp}$. (T1, @eq:frg-plus-one)
3. Tìm giới hạn Carnot của một tủ lạnh chạy giữa $\qty{270}{K}$ và $\qty{300}{K}$. (T1, @eq:sdl-fridge-limit)
4. Hai lớp có nhiệt trở $\qty{0.10}{K/W}$ và $\qty{0.30}{K/W}$ nằm nối tiếp, với $\qty{8}{K}$ chênh lệch qua cả hai. Tìm dòng nhiệt. (T1, @eq:htr-series)
:::

## Dự đoán

Một căn phòng được giữ ở $\qty{27}{°C}$ và đường phố bên ngoài ở $\qty{35}{°C}$. Trước khi đọc tiếp, bạn hãy đoán lượng nhiệt lớn nhất mà một máy điều hòa bất kì có thể chuyển ra khỏi phòng cho mỗi jun điện. Nó gần 4, 10, 40 hay 400? Bạn hãy ghi lại dự đoán và một lí do. Mục 1 trả lời câu hỏi này, rồi hỏi vì sao máy thật chỉ chuyển được 3 đến 6 jun.
