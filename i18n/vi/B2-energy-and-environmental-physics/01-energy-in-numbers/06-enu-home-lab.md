---
title: "Thực hành: điện năng của một ngôi nhà trong một ngày"
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/06-enu-home-lab.md
source_hash: "05054195"
translator: agent
reviewed_by: ""
---

Các con số của chương này cho tới đây đều lấy từ bảng. Bài thực hành này cho bạn một con số của riêng mình: điện năng mà nhà bạn dùng trong một ngày. Bạn đọc công tơ điện của nhà mỗi giờ, và đo lần lượt từng thiết bị lớn nhất bằng một ổ cắm đo điện năng. Sau đó bạn đặt nhà mình cạnh giá trị trung bình của Việt Nam.

::: lab lab:enu-home-day (Điện năng của một ngôi nhà trong một ngày) {kind=home kit=phone}
*Mục tiêu.* Tìm điện năng của một ngôi nhà trong một ngày từ công tơ điện, chia nó cho các thiết bị, và so sánh điện năng mỗi người của ngôi nhà với giá trị trung bình của Việt Nam.

*Dụng cụ.* Công tơ điện của nhà, hiển thị số kilôoát giờ tới $\qty{0.1}{kW h}$. Một ổ cắm đo điện năng, cắm giữa ổ điện và thiết bị, hiển thị số oát và số kilôoát giờ tới $\qty{0.01}{kW h}$. Một cuốn sổ, hoặc một điện thoại để chụp công tơ.

::: safety
Chỉ cắm ổ cắm đo điện năng vào ổ điện, và cắm thiết bị vào ổ cắm đo. Chỉ dùng ổ cắm đo cho những thiết bị có phích cắm và có dòng điện nhỏ hơn dòng định mức của nó. Không bao giờ mở công tơ điện, phích cắm, ổ điện hay bảng điện của nhà. Bình nóng lạnh hay điều hoà được đấu dây cố định thì không có phích cắm: hãy đọc công suất của chúng trên nhãn. Không chạy điều hoà khi đang mở cửa sổ. Hãy hỏi một người lớn trong nhà trước khi bắt đầu.
:::

*Cách làm.* @fig:enu-lab-kit vẽ hai đồng hồ đo.

1. *Cả nhà.* Đọc công tơ điện của nhà vào đầu mỗi giờ, từ 6:00 tới 23:00, và thêm một lần lúc 6:00 sáng hôm sau. Ghi lại từng số đọc và thời điểm.
2. *Tủ lạnh.* Cắm tủ lạnh qua ổ cắm đo điện năng trong 24 giờ, rồi đọc số kilôoát giờ lúc kết thúc.
3. *Mỗi thiết bị một lần dùng.* Chuyển ổ cắm đo sang ấm siêu tốc cho một lần đun, sang nồi cơm điện cho một bữa, và sang điều hoà cho một giờ chạy ban đêm. Ghi số kilôoát giờ của từng thiết bị.
4. *Phần còn lại.* Với thiết bị không có phích cắm, ghi công suất trên nhãn và thời gian nó chạy.
5. *Cả ngày.* Ghi số người ở nhà, và mỗi lần các thiết bị lớn chạy.

::: figure fig:enu-lab-kit {fig=b2-01-lab-kit width=0.85}
Dụng cụ của bài thực hành tại nhà, không theo tỉ lệ. Bên trái, công tơ điện của nhà chỉ $\qty{4826.4}{kW h}$, tới $\qty{0.1}{kW h}$. Bên phải, một ổ cắm đo điện năng cắm giữa ổ điện và ấm siêu tốc, hiển thị công suất tính bằng oát và điện năng tới $\qty{0.01}{kW h}$. Các số đọc là số đọc mô phỏng.
:::

*Phân tích.* Hiệu của hai số đọc công tơ là điện năng của giờ giữa hai lần đọc. Chia cho một giờ, ta được công suất trung bình của giờ đó. Công tơ chỉ tới phần mười kilôoát giờ, nên mỗi số đọc có thể thấp hơn giá trị thật tới $\qty{0.1}{kW h}$, và mỗi hiệu có thể lệch $\qty{0.1}{kW h}$ về một trong hai phía. Một hiệu trong một giờ mang sai số $\qty{0.1}{kW}$ ở công suất trung bình. Cả ngày, từ 6:00 tới 6:00, là một hiệu duy nhất, với cùng sai số $\qty{0.1}{kW h}$.

Tổng điện năng của các thiết bị đo lần lượt, tính theo thời gian chúng chạy, phải nhỏ hơn số của công tơ. Phần chênh là mọi thứ bạn không đo: đèn, quạt, ti vi, bộ sạc và điện chờ của nhiều thiết bị.

*Bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải số đo. Nó dành cho một ngôi nhà mô hình bốn người ở Hà Nội trong một ngày nóng tháng Sáu, với một chiếc điều hoà ở một phòng ngủ. Hãy dùng nó để thử cách phân tích của bạn trước khi lấy số liệu của riêng mình. Công tơ điện của nhà đọc như sau.

| Giờ | 6:00 | 7:00 | 8:00 | 9:00 | 10:00 | 11:00 | 12:00 | 13:00 | 14:00 | 15:00 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số đọc (kW h) | 4826,4 | 4826,6 | 4826,7 | 4827,1 | 4827,3 | 4827,7 | 4827,8 | 4828,0 | 4828,1 | 4828,2 |

| Giờ | 16:00 | 17:00 | 18:00 | 19:00 | 20:00 | 21:00 | 22:00 | 23:00 | 6:00 hôm sau |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số đọc (kW h) | 4828,5 | 4828,6 | 4829,0 | 4829,3 | 4830,8 | 4831,1 | 4831,3 | 4832,0 | 4837,0 |

Ổ cắm đo điện năng cho $\qty{1.10}{kW h}$ với tủ lạnh trong 24 giờ, $\qty{0.12}{kW h}$ với một lần đun của ấm siêu tốc, $\qty{0.32}{kW h}$ với một bữa của nồi cơm điện và $\qty{0.65}{kW h}$ với một giờ chạy điều hoà. Bình nóng lạnh được đấu dây cố định. Nhãn của nó ghi $\qty{2.5}{kW}$, và nó chạy nửa giờ từ 19:00. Ấm đun hai lần, nồi cơm nấu hai lần, và điều hoà chạy từ 22:00 tới 6:00.

Cả ngày. Từ 6:00 tới 6:00, ngôi nhà dùng $4837{,}0 - 4826{,}4 = \qty{10.6}{kW h}$, công suất trung bình $\qty{10.6}{kW h}/\qty{24}{h} = \qty{0.442}{kW}$. @fig:enu-lab-hours vẽ công suất của từng giờ. Công suất thấp vào ban ngày, lên đỉnh $\qty{1.5}{kW}$ trong giờ chạy bình nóng lạnh, và ở mức cao suốt đêm khi điều hoà chạy.

::: figure fig:enu-lab-hours {fig=b2-01-lab-hours width=0.9}
Các số đọc mô phỏng của công tơ trong bài thực hành, tính thành công suất trung bình của từng giờ từ 6:00 tới 23:00, và một giá trị trung bình cho cả đêm từ 23:00 tới 6:00. Các vạch sai số cho thấy sai số $\qty{0.1}{kW}$ mà phần mười của công tơ gây ra cho mỗi giờ. Đường nét đứt là công suất trung bình của tủ lạnh, $\qty{0.046}{kW}$. Các số đọc là mô phỏng, không phải số đo.
:::

Các thiết bị. Điều hoà chạy 8 giờ, $8 \times \qty{0.65}{kW h} = \qty{5.20}{kW h}$. Bình nóng lạnh dùng $\qty{2.5}{kW} \times \qty{0.5}{h} = \qty{1.25}{kW h}$. Nấu nướng tốn $2 \times 0{,}12 + 2 \times 0{,}32 = \qty{0.88}{kW h}$, và tủ lạnh $\qty{1.10}{kW h}$. Cộng lại là $\qty{8.43}{kW h}$, và phần còn lại của ngôi nhà dùng $10{,}6 - 8{,}43 = \qty{2.17}{kW h}$, với sai số $\qty{0.1}{kW h}$ của công tơ. @fig:enu-lab-sankey vẽ cả ngày thành một giản đồ Sankey. Điều hoà chiếm $5{,}20/10{,}6 = 49\,\%$ điện năng của ngày.

::: figure fig:enu-lab-sankey {fig=b2-01-lab-sankey width=0.85}
Giản đồ Sankey của ngày mô phỏng trong bài thực hành, vẽ đúng tỉ lệ. $\qty{10.6}{kW h}$ của công tơ chia thành điều hoà, $\qty{5.20}{kW h}$, phần còn lại của ngôi nhà, $\qty{2.17}{kW h}$, bình nóng lạnh, $\qty{1.25}{kW h}$, tủ lạnh, $\qty{1.10}{kW h}$, và nấu nướng, $\qty{0.88}{kW h}$. Các số đọc là mô phỏng, không phải số đo.
:::

Mỗi người. Bốn người dùng mỗi người $10{,}6/4 = \qty{2.65}{kW h}$. Năm 2023, các hộ gia đình Việt Nam dùng $\qty{2.34}{kW h}$ điện mỗi người mỗi ngày (@sec:enu-estimates), nên trong một ngày nóng, ngôi nhà mô hình dùng gấp $2{,}65/2{,}34 = 1{,}13$ lần giá trị trung bình. Điện năng của cả Việt Nam năm 2025 là $\qty{8.36}{kW h}$ mỗi người mỗi ngày (@ex:enu-estimates). Ngôi nhà chiếm $2{,}65/8{,}36 = 32\,\%$ con số đó; nhà máy, cửa hàng và văn phòng dùng phần còn lại.

*Mô hình.* Công tơ đếm năng lượng cuối cùng ở ngôi nhà. Ở chỗ điện được làm từ than hay khí, nhiên liệu đứng sau nó lớn gấp khoảng ba lần, theo nút ở @ex:enu-node. Một ngày nóng không phải là cả năm. Vào mùa đông, điều hoà tắt, và điện năng một ngày của ngôi nhà có thể chỉ còn một nửa. Các số đọc theo giờ cũng che đi những đỉnh ngắn: ấm siêu tốc tiêu thụ khoảng $\qty{2}{kW}$ trong ba phút, nhưng giờ của nó chỉ cao hơn mức nền $\qty{0.12}{kW h}$.

*Câu hỏi.* So sánh điện năng mỗi người của nhà bạn với giá trị trung bình $\qty{2.34}{kW h}$ mỗi ngày, và nêu thiết bị giải thích phần lớn mức chênh. Tìm tỉ lệ của tủ lạnh trong một ngày của nhà bạn, và so sánh với bản ghi mẫu. Vào một đêm không bật điều hoà, đọc công tơ khi cả nhà đi ngủ và đọc lại vào buổi sáng. Chia hiệu cho số giờ giữa hai lần đọc để tìm mức tải nền của nhà bạn, và giải thích vì sao một giờ là quá ngắn.
:::

Bài thực hành cho hai con số mà phần bài tập sẽ dùng. Ngôi nhà mô hình bốn người dùng $\qty{10.6}{kW h}$ trong một ngày nóng tháng Sáu, tức $\qty{2.65}{kW h}$ mỗi người. Riêng chiếc điều hoà dùng $\qty{5.20}{kW h}$ trong số đó, chỉ trong một đêm.
