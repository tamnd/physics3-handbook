---
title: "Thực hành: hạt cườm trên khay lắc"
source: content/T1-thermal-physics/14-statistics/05-stt-beads-lab.md
source_hash: "743697f7"
translator: agent
reviewed_by: ""
---

Bạn không quay phim được các phân tử của không khí, nhưng quay phim được các hạt cườm. Trên một cái khay bị lắc, chúng chạy khắp nơi, va vào nhau và chia nhau năng lượng một cách ngẫu nhiên. Một chiếc điện thoại nhìn từ trên xuống ghi lại từng hạt đi đâu. Tốc độ của chúng phân bố ra sao? @fig:stt-lab-setup vẽ bộ dụng cụ.

::: figure fig:stt-lab-setup {fig=t1-14-lab-setup width=1}
Bộ dụng cụ của @lab:stt-beads, hình không theo tỉ lệ. (a) Hai thanh gỗ gác ngang hai chồng sách. Chúng đỡ một điện thoại nhìn xuống khay hạt cườm. (b) Hai khung hình của đoạn phim, chồng lên nhau. Mỗi mũi tên nối hai vị trí của một hạt, và chiều dài của nó cho biết tốc độ.
:::

Hạt cườm trên khay chuyển động trong một mặt phẳng, và điều này làm thay đổi định luật. Giờ đây vận tốc có hai thành phần chứ không phải ba.

::: derivation der:stt-lab-plane (Phân bố của các tốc độ trong mặt phẳng)
Trong mặt phẳng $v_x$, $v_y$, mật độ của các điểm vận tốc giảm như $e^{-v^2/v_\mathrm{p}^2}$, giống như trong @der:stt-maxwell-boltzmann. Nhưng các tốc độ từ $v$ tới $v + \mathrm{d}v$ bây giờ lấp đầy một vành tròn mỏng, không phải một vỏ cầu. Diện tích của vành là $2\pi v\,\mathrm{d}v$, chỉ có một thừa số $v$ thay vì hai. Các diện tích cộng lại bằng 1 khi
$$ f(v) = \frac{2v}{v_\mathrm{p}^2}\,e^{-v^2/v_\mathrm{p}^2} . $$ {#eq:stt-lab-plane}
Tỉ lệ các hạt nhanh hơn $v$ là tích phân từ $v$ trở đi, bằng $e^{-v^2/v_\mathrm{p}^2}$. Giá trị trung bình của $v^2$ là $v_\mathrm{p}^2$, nên $v_\mathrm{rms} = v_\mathrm{p}$. Tốc độ trung bình là $\bar{v} = \tfrac12\sqrt\pi\,v_\mathrm{p}$. Gộp lại,
$$ \frac{v_\mathrm{rms}}{\bar{v}} = \frac{2}{\sqrt\pi} = 1.128 . $$ {#eq:stt-lab-ratio}
:::

::: lean der:stt-lab-plane
Lean kiểm tra các tích phân của phép suy ra này với $v_\mathrm{p} > 0$. Mật độ @eq:stt-lab-plane có tổng bằng 1. Phần nhanh hơn $v$ là $e^{-v^2/v_\mathrm{p}^2}$, và tỉ số của hai tốc độ là $2/\sqrt\pi$. Việc các hạt cườm tuân theo quy luật này là giả thiết, và bài thí nghiệm kiểm tra giả thiết đó.
:::

Tỉ số này là một phép thử nhanh. Nó không phụ thuộc vào việc bạn lắc mạnh hay nhẹ. Nếu mọi hạt có cùng một tốc độ, nó bằng 1. Với một chất khí trong không gian, nó bằng $1{,}225/1{,}128 = 1{,}085$.

::: simulation sim:stt-gasbox (Từ một tốc độ tới một phân bố, trong mặt phẳng) {sim=gasbox}
Va chạm thật có dẫn tới @eq:stt-lab-plane không? Chương trình `sims/T1/gasbox` của Chương 2 (@sim:gas-gasbox) cho 400 đĩa cứng xuất phát với cùng một tốc độ và theo dõi từng va chạm. Khác với @fig:stt-hits, ở đây không có va chạm nào được chọn bằng cách rút thăm. Tỉ số $\overline{v^4}/(\overline{v^2})^2$ cho biết các tốc độ đã tản ra tới đâu. Lúc đầu nó bằng 1, còn định luật trong mặt phẳng cho 2. Sau 2,2 va chạm tính cho mỗi đĩa, nó là 1,46, và sau khoảng chín va chạm nó đạt tới 2. Từ đó nó dao động quanh giá trị này, vì 400 đĩa vẫn còn ít. Chương trình còn gom 20 000 tốc độ từ 50 lần chụp chiếc hộp và xếp chúng vào 20 cột. Phép thử các cột với định luật cho $\chi^2 = 10{,}9$ (F2). Nếu chỉ có ngẫu nhiên thì giá trị này vào khoảng 19, nên các tốc độ phù hợp với định luật. Cờ `-n` là số đĩa, còn `-seed` chọn các hướng khác lúc đầu.
:::

::: lab lab:stt-beads (Tốc độ của các hạt cườm bị lắc) {kind=home kit=phone}
*Mục tiêu.* Đo tốc độ của 240 hạt cườm trên một cái khay bị lắc. So sánh phân bố của chúng với @eq:stt-lab-plane, và so tỉ số giữa tốc độ căn quân phương và tốc độ trung bình với 1,128.

*Dụng cụ.* Dùng một cái khay phẳng có thành, cỡ \qty{30}{cm} nhân \qty{20}{cm}, và 30 hạt cườm nhựa tròn cùng cỡ, đường kính khoảng \qty{6}{mm}. Tốt nhất là hạt có hai hoặc ba màu, vì khi đó bạn phân biệt được các hạt nằm cạnh nhau. Bạn còn cần một điện thoại, hai chồng sách, hai thanh gỗ dài khoảng \qty{60}{cm}, một cây thước và băng dính. Chương trình miễn phí Tracker chạy trên máy tính và đọc các vị trí từ đoạn phim.

*Các bước.*

1. Đặt khay lên một cái bàn nhẵn và dán thước vào thành khay. Gác hai thanh gỗ cạnh nhau, ngang qua hai chồng sách, cao hơn khay khoảng \qty{40}{cm}, và chừa một khe hở ở giữa. Dán điện thoại lên trên bằng băng dính, sao cho camera nhìn thẳng xuống qua khe.
2. Thả các hạt vào. Dùng tay lắc khay qua lại vài xentimét, khoảng ba lần trong một giây, và luôn đổi hướng. Lắc tới khi các hạt chạy khắp mặt khay.
3. Bắt đầu quay phim với 30 khung hình trong một giây, ở chỗ đủ sáng. Lắc trong mười giây, rồi giữ khay đứng yên thật nhanh. Chỉ dùng các khung hình trong nửa giây đầu sau đó.
4. Lặp lại bước 3 cho tới khi bạn có tám đoạn phim tốt.
5. Mở từng đoạn phim trong Tracker. Đặt tỉ lệ bằng cây thước. Chọn hai khung hình cách nhau hai bước, tức \qty{0.0667}{s}. Đánh dấu từng hạt trong cả hai khung.
6. Với mỗi hạt, chia khoảng cách giữa hai vị trí cho \qty{0.0667}{s}. Bỏ qua hạt nào va vào hạt khác hoặc vào thành khay giữa hai khung hình.
7. Xếp 240 tốc độ vào các khoảng rộng \qty{4}{cm/s}, rồi đếm.

::: safety
Hạt cườm trên sàn nhà trơn như băng. Hãy nhặt hết những hạt nhảy ra khỏi khay. Để chúng xa tầm tay trẻ nhỏ, vì các em có thể nuốt. Lắc trên một cái bàn không có đồ dễ vỡ ở gần.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đếm của @tbl:stt-lab là số đọc mô phỏng, không phải kết quả đo. Máy tính rút 240 vận tốc từ @eq:stt-lab-plane với tốc độ căn quân phương \qty{12}{cm/s}. Sau đó mỗi vị trí nhận một sai số ngẫu nhiên \qty{0.05}{cm} theo mỗi trục, như khi đọc bằng mắt.

| tốc độ (cm/s) | số hạt | định luật trên mặt phẳng | định luật của chất khí |
| --- | --- | --- | --- |
| 0 tới 4 | 21 | 26 | 12 |
| 4 tới 8 | 71 | 63 | 59 |
| 8 tới 12 | 63 | 67 | 81 |
| 12 tới 16 | 45 | 47 | 57 |
| 16 tới 20 | 30 | 24 | 24 |
| 20 tới 24 | 6 | 9 | 6 |
| 24 tới 28 | 3 | 3 | 1 |
| 28 tới 32 | 1 | 1 | 0 |

: Tốc độ của 240 hạt cườm. Hai cột cuối là dự đoán của @eq:stt-lab-plane và @eq:stt-maxwell-boltzmann với cùng một tốc độ căn quân phương. Số đọc mô phỏng. {#tbl:stt-lab}

*Tỉ số.* Trung bình của 240 tốc độ là \qty{10.37}{cm/s}, và tốc độ căn quân phương của chúng là \qty{11.70}{cm/s}. Tỉ số là 1,128, đúng như @eq:stt-lab-ratio. Giá trị 1,085 của chất khí ở cách đó khá xa.

*Các cột.* Đặt $v_\mathrm{p} = \qty{11.7}{cm/s}$ vào định luật trên mặt phẳng. Giữa $v_1$ và $v_2$, nó dự đoán $240\,(e^{-v_1^2/v_\mathrm{p}^2} - e^{-v_2^2/v_\mathrm{p}^2})$ hạt. @fig:stt-lab-readings so sánh con số này với số đếm. Các cột đi theo định luật trên mặt phẳng. Dưới \qty{4}{cm/s} có 21 hạt, trong khi định luật của chất khí chỉ có chỗ cho 12 hạt. So với một vỏ cầu, một vành tròn có nhiều chỗ hơn cho các hạt chậm.

::: figure fig:stt-lab-readings {fig=t1-14-lab-readings width=0.9}
Số đọc mô phỏng của @lab:stt-beads. Các cột đếm 240 hạt theo từng khoảng rộng \qty{4}{cm/s}. Đường liền nét là @eq:stt-lab-plane, đường đứt nét là định luật của chất khí, cả hai đều dùng tốc độ căn quân phương của các số đọc.
:::

*Sai số.* Một cột có $n$ hạt thăng giáng khoảng $\sqrt n$. Với cột thứ hai, con số ấy là 8, nên 71 so với 63 chẳng có gì lạ. Tỉ số thăng giáng 0,011 từ bộ 240 hạt này sang bộ khác. Khoảng cách giữa 1,128 và 1,085 lớn gấp bốn lần chừng ấy, nên 240 hạt là đủ để phân biệt mặt phẳng với không gian. Sai số vị trí làm các hạt chậm trông nhanh hơn, tới \qty{1}{cm/s}, và ít ảnh hưởng nhất tới các hạt nhanh. Để hai khung hình cách nhau lâu hơn thì sai số này giảm, nhưng khi đó sẽ có nhiều hạt va phải thứ gì đó hơn.

*Cái khay không phải là gì.* Các hạt cườm không phải một chất khí cân bằng. Chúng mất năng lượng ở mỗi cú va và khi lăn, và chỉ có tay bạn bù lại. Hạt ở gần thành khay được bù nhiều hơn hạt ở giữa. Vì thế hạt cườm thật có thể lệch khỏi định luật trên mặt phẳng, với quá nhiều hạt chậm và một cái đuôi dài hơn gồm các hạt nhanh. Nếu tỉ số của bạn vượt 1,15 thì đó là một kết quả, không phải một lỗi.

::: check chk:stt-beads-lab
1. Theo định luật trên mặt phẳng, bao nhiêu trong 240 hạt nhanh hơn \qty{20}{cm/s}? Số đếm được là bao nhiêu?
2. Một hạt đi được \qty{0.90}{cm} giữa hai khung hình. Tốc độ của nó là bao nhiêu?
3. Bạn lắc mạnh gấp đôi, và mọi tốc độ tăng gấp đôi. Tỉ số của @eq:stt-lab-ratio thay đổi thế nào?
4. Vì sao phải lấy các khung hình trong nửa giây đầu sau khi khay dừng?
:::
