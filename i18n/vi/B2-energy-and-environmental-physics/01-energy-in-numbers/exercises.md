---
title: Bài tập
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/exercises.md
source_hash: "491341cf"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp án với số chữ số có nghĩa của dữ liệu. Một năm có 8760 giờ trừ khi bài nói khác. Một giá trị được ghi là giá trị mô hình là một số tròn cho một mô hình, không phải một phép đo.

## Đơn vị và một người

::: exercise exr:enu-phone (Bộ sạc của một chiếc điện thoại) {level=1 kind=computation}
Mỗi ngày pin điện thoại nhận $\qty{15}{W h}$, một giá trị mô hình. Bộ sạc đưa $80\,\%$ năng lượng lấy từ ổ cắm vào pin. (a) Tìm năng lượng lấy từ ổ cắm trong một năm, tính bằng kW h. (b) Tìm công suất trung bình của bộ sạc. (c) Tính nó theo phần trăm của điện năng bình quân đầu người của Việt Nam năm 2025, $\qty{348}{W}$.
:::

::: exercise exr:enu-units-vn (Điện năng của Việt Nam theo ba đơn vị) {level=1 kind=computation}
Năm 2025 Việt Nam sản xuất $\qty{310}{TW h}$ điện [@owid2026energy]. (a) Đổi nó ra exajun. (b) Đổi nó ra triệu tấn dầu tương đương. (c) Tính nó dưới dạng công suất trung bình bằng gigaoát, và tìm số nhà máy điện $\qty{1.0}{GW}$ chạy suốt năm cần để làm ra lượng điện đó.
:::

::: exercise exr:enu-countries (Ba nước năm 2025) {level=1 kind=data}
Bảng cho năng lượng sơ cấp và dân số của ba nước năm 2025 [@owid2026energy].

| Nước | Năng lượng sơ cấp (TW h) | Dân số (triệu) |
| --- | --- | --- |
| Indonesia | 3199 | 285,7 |
| Ai Cập | 1102 | 118,4 |
| Đức | 2790 | 84,1 |

(a) Tìm năng lượng bình quân đầu người của mỗi nước dưới dạng công suất trung bình tính bằng kilôoát, và tính bằng kW h mỗi ngày. (b) Tính mỗi giá trị theo bội số của công suất của thức ăn, $\qty{96.9}{W}$. (c) Nêu tên những nước trên mức trung bình thế giới $\qty{2.31}{kW}$.
:::

::: exercise exr:enu-vn-growth (Ba mươi lăm năm tăng trưởng) {level=2 kind=data}
Năm 1990 Việt Nam dùng $\qty{66.62}{TW h}$ năng lượng sơ cấp và có 65,50 triệu dân. Năm 2025 Việt Nam dùng $\qty{1305.3}{TW h}$ và có 101,6 triệu dân [@owid2026energy]. (a) Tìm năng lượng bình quân đầu người bằng kW h trong cả hai năm, và thừa số tăng trưởng. (b) Tìm mức tăng trung bình mỗi năm theo phần trăm, nếu sự tăng trưởng là đều. (c) Tìm thời gian để năng lượng bình quân đầu người tăng gấp đôi với tốc độ đó. (d) Tìm thừa số tăng trưởng của dân số và của tổng năng lượng. Chứng tỏ rằng thừa số thứ hai bằng tích của thừa số thứ nhất với thừa số của câu (a).
:::

## Năng lượng sơ cấp, cuối cùng và hữu ích

::: exercise exr:enu-two-shares (Một nước được đếm hai lần) {level=2 kind=computation}
Một nước mô hình đốt nhiên liệu chứa $\qty{400}{TW h}$ năng lượng hoá học trong một năm. Các đập thuỷ điện của nước đó phát $\qty{41}{TW h}$ điện, còn các lò phản ứng phát $\qty{33}{TW h}$ với hiệu suất $33\,\%$. (a) Tìm năng lượng sơ cấp của nước đó và tỉ trọng của thuỷ điện và điện hạt nhân theo phương pháp hàm lượng năng lượng vật lí. (b) Làm lại theo phương pháp thay thế, với $\eta_\text{s} = 0{,}410$. (c) Giải thích vì sao thứ tự của thuỷ điện và điện hạt nhân đổi chỗ giữa hai cách đếm.
:::

::: exercise exr:enu-share-proof (Vì sao phương pháp thay thế làm tỉ trọng lớn hơn) {level=3 kind=derivation}
Một nước có năng lượng sơ cấp $F$ từ nhiên liệu, được đếm như nhau theo cả hai phương pháp, và một nguồn không có nhiên liệu phát ra điện năng $e$. Viết tỉ trọng của nguồn đó theo phương pháp hàm lượng năng lượng vật lí, $s_\text{phys}$, và theo phương pháp thay thế với hệ số $\eta_\text{s}$, $s_\text{sub}$. Chứng tỏ rằng $s_\text{sub} > s_\text{phys}$ mỗi khi $0 < \eta_\text{s} < 1$ và $F > 0$, và hai tỉ trọng bằng nhau khi $\eta_\text{s} = 1$. Sau đó chứng tỏ rằng $s_\text{sub}/s_\text{phys} < 1/\eta_\text{s}$, như trong @ex:enu-shares-vn.
:::

::: exercise exr:enu-gas-stove (Ấm điện hay bếp ga) {level=2 kind=computation}
Để pha trà, người ta đun $\qty{1.0}{kg}$ nước từ $\qty{25}{°C}$ tới $\qty{100}{°C}$, với $c = \qty{4.19}{kJ/(kg.K)}$. (a) Tìm năng lượng hữu ích. (b) Tìm năng lượng sơ cấp cho ấm điện của @ex:enu-chain, lấy điện từ nhà máy than $38\,\%$ qua lưới điện $94\,\%$. (c) Một bếp ga đưa $40\,\%$ năng lượng của khí vào nước, một giá trị mô hình. Tìm năng lượng sơ cấp của khí. (d) Làm lại câu (b) với một nhà máy nhiệt điện khí $55\,\%$. Nói xem cách đun nào dùng ít năng lượng sơ cấp nhất.
:::

## Dòng năng lượng, ước lượng và bài thực hành

::: exercise exr:enu-refinery-node (Từ dầu thô tới chuyển động) {level=2 kind=data}
Năm 2023, các nhà máy lọc dầu của Việt Nam nhận vào $\qty{668057}{TJ}$ dầu thô và đưa ra $\qty{620729}{TJ}$ sản phẩm dầu [@unsd2025balances]. @fig:enu-ex-refinery vẽ nút này. (a) Đổi cả hai dòng sang TW h và tìm hiệu suất của các nhà máy lọc dầu. (b) Một xe máy chạy xăng biến $21\,\%$ năng lượng của nhiên liệu thành chuyển động, bằng hiệu suất của khu vực giao thông trong @fig:enu-llnl. Tìm phần dầu thô cuối cùng trở thành chuyển động. (c) Một xe máy điện biến $80\,\%$ điện năng lấy từ ổ cắm thành chuyển động, một giá trị mô hình. Xe được sạc bằng điện của các nhà máy điện đốt nhiên liệu trong @ex:enu-node, qua lưới điện của @sec:enu-flows, lưới này giao $\qty{252.0}{TW h}$ trên mỗi $\qty{277.6}{TW h}$ nhận vào. Tìm phần nhiên liệu cuối cùng trở thành chuyển động, rồi so sánh hai chiếc xe máy.
:::

::: figure fig:enu-ex-refinery {fig=b2-01-ex-refinery width=0.6}
Nút của các nhà máy lọc dầu của Việt Nam năm 2023, vẽ theo tỉ lệ [@unsd2025balances]. Dầu thô đi vào bên trái, sản phẩm dầu đi ra bên phải, và một dải xám mảnh của năng lượng thải bỏ rẽ lên trên.
:::

::: exercise exr:enu-useful-vn (Năng lượng hữu ích của Việt Nam) {level=2 kind=data}
@fig:enu-ex-useful cho năng lượng cuối cùng của từng khu vực ở Việt Nam năm 2023 [@unsd2025balances], cùng với hiệu suất của nơi sử dụng mà biểu đồ trong @fig:enu-llnl lấy cho Hoa Kỳ [@llnl2026flow]. (a) Tìm năng lượng hữu ích của từng khu vực. (b) Tìm năng lượng hữu ích của cả nước, tính theo tỉ lệ của năng lượng cuối cùng, $\qty{826.6}{TW h}$, và của tổng cung, $\qty{1219.3}{TW h}$. (c) Cộng phần năng lượng mà nơi sử dụng thải bỏ vào $\qty{361.7}{TW h}$ đã bị thải bỏ trước đó. Cho biết tổng cộng bao nhiêu phần của tổng cung bị thải bỏ, rồi so sánh với Hoa Kỳ.
:::

::: figure fig:enu-ex-useful {fig=b2-01-ex-useful width=0.8}
Năng lượng cuối cùng của bốn khu vực ở Việt Nam năm 2023, tính bằng TW h, với hiệu suất của nơi sử dụng trong mỗi khu vực ghi phía trên cột [@unsd2025balances; @llnl2026flow]. Các hiệu suất này là những giá trị mà Phòng thí nghiệm Quốc gia Lawrence Livermore lấy cho Hoa Kỳ.
:::

::: exercise exr:enu-lab-home (Một tháng của ngôi nhà mô hình) {level=2 kind=data}
Ngôi nhà mô hình của @lab:enu-home-day dùng $\qty{10.6}{kW h}$ trong một ngày nóng của tháng Sáu, trong đó điều hoà dùng $\qty{5.20}{kW h}$. @fig:enu-ex-meter cho thấy công tơ điện của nhà lúc 6:00 ngày 1 tháng Sáu và lúc 6:00 ngày 1 tháng Bảy. (a) Tìm điện năng trung bình của một ngày trong tháng Sáu và so sánh với ngày của bài thực hành. (b) Một điều hoà biến tần dùng ít hơn $35\,\%$ điện năng cho cùng một lượng làm mát, một giá trị mô hình. Tìm phần điện năng nó tiết kiệm được trong một ngày như ngày của bài thực hành, và tỉ lệ của phần đó trong ngày. (c) Coi điện năng của chiếc điều hoà cũ trong một đêm là do các nhà máy điện đốt nhiên liệu của @ex:enu-node sản xuất. Điện được truyền qua lưới điện của @sec:enu-flows, lưới này giao $\qty{252.0}{TW h}$ trên mỗi $\qty{277.6}{TW h}$ nhận vào. Tìm lượng nhiên liệu mà các nhà máy điện đốt cho nó.
:::

::: figure fig:enu-ex-meter {fig=b2-01-ex-meter width=0.7}
Công tơ điện của ngôi nhà mô hình trong bài thực hành lúc 6:00 ngày 1 tháng Sáu, $\qty{4826.4}{kW h}$, và lúc 6:00 ngày 1 tháng Bảy, $\qty{5130.6}{kW h}$. Đây là số đọc mô phỏng.
:::

::: exercise exr:enu-rice-cooker (Nồi cơm điện giữ ấm) {level=1 kind=computation}
@fig:enu-ex-cooker cho thấy công suất của một nồi cơm điện mô hình. Nồi lấy $\qty{600}{W}$ trong $\qty{30}{min}$ để nấu, rồi lấy $\qty{40}{W}$ trong $\qty{3}{h}$ để giữ ấm cơm. (a) Tìm năng lượng của phần nấu, của phần giữ ấm và của cả bữa. (b) Tìm tỉ lệ của phần giữ ấm. (c) Một nhà bốn người nấu hai bữa như vậy mỗi ngày. Tìm năng lượng cho mỗi người trong một ngày, và tính nó theo tỉ lệ của $\qty{2.34}{kW h}$ điện năng mà một người ở Việt Nam dùng tại nhà mỗi ngày.
:::

::: figure fig:enu-ex-cooker {fig=b2-01-ex-cooker width=0.8}
Công suất của một nồi cơm điện mô hình theo thời gian: $\qty{600}{W}$ trong $\qty{30}{min}$ để nấu, rồi $\qty{40}{W}$ trong $\qty{3}{h}$ để giữ ấm. Diện tích dưới mỗi phần là năng lượng của phần đó.
:::

::: exercise exr:enu-solar-roof (Tấm pin trên một mái nhà ở Hà Nội) {level=2 kind=computation}
Một ngôi nhà ở Hà Nội lắp $\qty{20}{m^2}$ tấm pin mặt trời trên mái (@fig:enu-ex-roof). Ánh sáng mặt trời chiếu lên một mặt nằm ngang ở Hà Nội vào khoảng $\qty{1330}{kW h/m^2}$ mỗi năm [@gsa2026]; lấy cùng giá trị đó cho các tấm pin. Tấm pin biến $20\,\%$ ánh sáng mặt trời thành điện, còn bộ biến tần và dây dẫn truyền tiếp $85\,\%$ của lượng điện đó, cả hai đều là giá trị mô hình. (a) Tìm điện năng của mái nhà trong một năm và giá trị trung bình của nó trong một ngày. (b) So sánh với một ngày của ngôi nhà mô hình trong @lab:enu-home-day. (c) Giải thích vì sao mái nhà này vẫn không thể chạy chiếc điều hoà của ngôi nhà đó vào ban đêm nếu không có pin lưu trữ hoặc lưới điện.
:::

::: figure fig:enu-ex-roof {fig=b2-01-ex-roof width=0.65}
Một ngôi nhà có $\qty{20}{m^2}$ tấm pin mặt trời trên mái, không theo tỉ lệ. Ánh sáng mặt trời $\qty{1330}{kW h/m^2}$ mỗi năm chiếu lên các tấm pin, và chúng chuyển $20\,\%$ lượng đó thành điện. Bộ biến tần chuyển $85\,\%$ lượng điện đó tới ngôi nhà.
:::
