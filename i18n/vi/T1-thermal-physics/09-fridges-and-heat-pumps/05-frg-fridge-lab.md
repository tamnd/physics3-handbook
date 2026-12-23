---
title: "Thực hành: hệ số hiệu năng của tủ lạnh gia đình"
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/05-frg-fridge-lab.md
source_hash: "e59a5329"
translator: agent
reviewed_by: ""
---

Tủ lạnh trong bếp giấu hệ số hiệu năng của nó, nhưng một công tơ ở phích cắm và vài chai nước ấm có thể tìm ra. Tủ lạnh phải lấy nhiệt của nước ra khỏi khoang tủ. Công tơ cho thấy phần điện năng thêm mà việc ấy tốn. @fig:frg-lab-setup vẽ bộ dụng cụ.

::: figure fig:frg-lab-setup {fig=t1-09-lab-setup width=0.8}
Bộ dụng cụ của @lab:frg-fridge-cop, không theo tỉ lệ. Công tơ điện đặt giữa ổ cắm trên tường và phích cắm của tủ lạnh. Sáu chai nước ấm đứng trong khoang tủ, đầu dò của nhiệt kế nhà bếp nằm trong chai ở giữa. Sợi dây mảnh của nó chạy ra ngoài dưới gioăng cửa.
:::

::: lab lab:frg-fridge-cop (Hệ số hiệu năng của tủ lạnh nhà bếp) {kind=home kit=kitchen}
*Mục tiêu.* Tìm nhiệt lượng tủ lạnh nhà bếp lấy đi từ một lượng nước ấm, và phần điện năng thêm mà việc ấy tốn. Tỉ số của chúng là $K_\mathrm{fr}$ của tủ lạnh, ở các nhiệt độ trong bếp nhà bạn.

*Dụng cụ.* Cần một công tơ điện cắm ổ đọc tới \qty{0.01}{kW.h}, và một nhiệt kế nhà bếp có đầu dò trên dây mảnh. Thêm sáu chai nhựa \qty{1.5}{L}, cân nhà bếp và ấm đun nước. Nếu được, hãy dùng tủ lạnh không có ngăn đá, hoặc để ngăn đá trống và đóng kín.

*Các bước.*

1. Chuyển sữa, thịt và cá sang tủ lạnh khác hoặc thùng giữ lạnh, vì các chai ấm sẽ làm ấm thức ăn bên cạnh. Cắm tủ lạnh vào công tơ, và công tơ vào ổ trên tường. Để tủ lạnh với những đồ còn lại trong trọn một ngày, cửa đóng, rồi đọc công tơ. Đó là mức dùng nền của tủ lạnh trong một ngày.
2. Đổ đầy sáu chai bằng nước từ ấm và vòi nước lạnh, sao cho nước ở khoảng \qty{40}{°C}. Cân cả sáu chai cùng nhau, rồi trừ đi khối lượng sáu chai rỗng.
3. Đẩy đầu dò vào chai ở giữa qua một lỗ trên nắp, và đọc nhiệt độ nước.
4. Đặt công tơ về không. Cho các chai vào tủ lạnh ngay, và luồn dây dưới gioăng cửa.
5. Đọc nhiệt độ và công tơ mỗi hai giờ trong lúc bạn thức, không mở cửa, trong một ngày.
6. Ghi nhiệt độ của căn bếp lúc bắt đầu và lúc kết thúc.

::: safety
Nước ấm \qty{40}{°C} không gây bỏng, nhưng nước vừa từ ấm ra thì có, nên hãy pha nó trong bình trước. Dùng công tơ chịu được dòng điện của tủ lạnh, và để nước tránh xa nó và phích cắm. Không bao giờ mở mặt sau tủ lạnh hay bẻ các ống của nó. Isobutan bên trong cháy được, và các dàn ở mặt sau có thể nóng.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong @tbl:frg-lab là số đọc mô phỏng, không phải kết quả đo thật. Chúng được tạo từ mô hình tủ lạnh có mức dùng nền \qty{0.60}{kW.h} mỗi ngày và $K_\mathrm{fr} = 1{,}6$. Khoang tủ ở \qty{4.0}{°C}, và \qty{9.0}{kg} nước nguội dần về nhiệt độ ấy với hằng số thời gian \qty{4.0}{h}. Đầu dò đọc theo bước \qty{0.1}{°C} và công tơ theo bước \qty{0.01}{kW.h}.

| $t$ (h) | nước (°C) | công tơ (kW.h) |
| --- | --- | --- |
| 0 | 40,0 | 0,00 |
| 2 | 25,8 | 0,14 |
| 4 | 17,2 | 0,25 |
| 6 | 12,0 | 0,33 |
| 8 | 8,9 | 0,40 |
| 10 | 7,0 | 0,47 |
| 12 | 5,7 | 0,52 |
| 14 | 5,1 | 0,58 |
| 16 | 4,7 | 0,63 |
| 18 | 4,4 | 0,68 |
| 20 | 4,2 | 0,74 |
| 22 | 4,2 | 0,79 |
| 24 | 4,1 | 0,84 |

: Nước trong tủ lạnh và số đọc của công tơ trong một ngày, với mức dùng nền \qty{0.60}{kW.h} mỗi ngày. Số đọc mô phỏng. {#tbl:frg-lab}

*Nhiệt lượng được chuyển.* Nước nguội từ \qty{40.0}{°C} xuống \qty{4.1}{°C}, tức \qty{35.9}{K}. Với nhiệt dung riêng của @sec:cal-heat-capacity, nước mất
$$ Q_\mathrm{c} = 9.0 \times 4186 \times 35.9 = \qty{1.35}{MJ} = \qty{0.376}{kW.h} . $$
Nhựa của các chai giữ lượng nhiệt cỡ \qty{1}{\%} lượng ấy, và ta bỏ qua nó.

*Công vào.* Trong ngày, công tơ đếm được \qty{0.84}{kW.h}, so với mức dùng nền \qty{0.60}{kW.h}. Phần thêm \qty{0.24}{kW.h} dành cho nhiệt của nước, nên
$$ K_\mathrm{fr} = \frac{0.376}{0.24} = 1.57 . $$

@fig:frg-lab-readings vẽ các số đọc. Lúc đầu nước nguội nhanh, khi còn ấm hơn khoang tủ nhiều, và công tơ cũng tăng nhanh theo. Cuối ngày, nước nằm ở nhiệt độ của khoang tủ, và công tơ tăng theo tốc độ nền.

::: figure fig:frg-lab-readings {fig=t1-09-lab-readings width=1}
Số đọc mô phỏng của @lab:frg-fridge-cop. (a) Nhiệt độ của nước theo thời gian, giảm dần về khoang tủ ở \qty{4.0}{°C}. (b) Số đọc của công tơ, với mức dùng nền của tủ lạnh là đường nét đứt. Khoảng cách giữa chúng lúc cuối là công dành cho nhiệt của nước.
:::

*Các sai số.* Công tơ đọc theo bước \qty{0.01}{kW.h}, nên phần thêm \qty{0.24}{kW.h} có thể lệch khoảng \qty{0.01}{kW.h}, cỡ \qty{4}{\%}. Mức dùng nền là chỗ đáng ngờ hơn. Nó thay đổi theo căn bếp và theo số lần mở cửa, và chênh \qty{0.02}{kW.h} trong một ngày làm $K_\mathrm{fr}$ lệch khoảng 0,1. Vậy tủ lạnh có $K_\mathrm{fr} = 1{,}6 \pm 0{,}1$.

*So với giới hạn.* Khoang tủ ở gần \qty{5}{°C} và căn bếp ở gần \qty{21}{°C}. Theo @eq:sdl-fridge-limit, tủ lạnh thuận nghịch giữa hai nhiệt độ ấy sẽ đạt $278{,}15/16 = 17{,}4$. Chất lỏng của tủ lạnh thật chạy lạnh hơn khoang tủ và ấm hơn căn bếp nhiều. Với chất lỏng như thế, chu trình lí tưởng của @ex:frg-isobutane cho 2,75. Tủ lạnh đạt khoảng \qty{57}{\%} mức ấy. Phần còn lại mất ở máy nén, động cơ của nó và hơi ấm của @sec:frg-vapour-compression.

::: check chk:frg-fridge-lab
1. Vì sao phải đo mức dùng nền của tủ lạnh trước khi cho nước vào?
2. Dùng @tbl:frg-lab để tìm nhiệt lượng tủ lạnh lấy đi từ nước trong hai giờ đầu. Tìm cả phần điện năng thêm trong thời gian ấy.
3. Tìm năng lượng thực mà tủ lạnh truyền cho không khí trong bếp cả ngày, kể cả nhiệt của nước.
4. Căn bếp ấm lên \qty{3}{K} vào ngày thử. Điều đó làm $K_\mathrm{fr}$ lớn hơn hay nhỏ hơn, và vì sao?
:::
