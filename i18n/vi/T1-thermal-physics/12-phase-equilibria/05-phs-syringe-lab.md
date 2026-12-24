---
title: "Thực hành: nước sôi trong một xilanh"
source: content/T1-thermal-physics/12-phase-equilibria/05-phs-syringe-lab.md
source_hash: "cbf8a8ea"
translator: agent
reviewed_by: ""
---

Nồi trên bếp chỉ cho thấy nhiệt độ sôi ở áp suất của căn phòng. Muốn vẽ lại đường của @fig:phs-curve, áp suất phải thay đổi. Xilanh và cảm biến áp suất của @lab:gas-syringe-count làm được việc đó ngay trên bàn bếp. Kéo pit-tông xuống thì áp suất trên chút nước nóng giảm dần tới khi nước sôi. Áp suất lúc những bọt đầu tiên xuất hiện là áp suất hơi bão hoà ở nhiệt độ của nước (@fig:phs-lab-setup).

::: figure fig:phs-lab-setup {fig=t1-12-lab-setup width=1 interactive=phs-syringe}
Bộ dụng cụ của @lab:phs-syringe-boil, hình vẽ không theo tỉ lệ. (a) Xilanh \qty{60}{mL} đứng đầu hướng lên trong một kẹp, với \qty{10}{mL} nước nóng trên pit-tông. Một ống ngắn nối đầu xilanh với chai có cảm biến BMP280 của @lab:gas-syringe-count. Bình nước nóng chứa đầu đo. (b) Khi pit-tông bị kéo xuống, không khí bị nhốt tràn ra một khoảng lớn hơn và áp suất của nó giảm. Khi áp suất giảm tới áp suất hơi bão hoà của nước, nước sôi.
:::

::: lab lab:phs-syringe-boil (Nước sôi trong một xilanh) {kind=home kit=maker}
*Mục tiêu.* Làm nước nóng sôi ở áp suất từ khoảng 40 tới \qty{70}{kPa} bằng cách kéo pit-tông của một xilanh. Đo áp suất lúc có những bọt đầu tiên ở sáu nhiệt độ, từ \qty{90}{°C} xuống \qty{78}{°C}. So các số đọc với đường áp suất hơi bão hoà, và tìm ẩn nhiệt từ độ dốc của chúng.

*Dụng cụ.* Dùng xilanh, ống nối, chai có BMP280 và Arduino của @lab:gas-syringe-count, cùng đầu đo DS18B20 của @lab:tem-jar-zero. Cần thêm một ấm đun nước, một bình thủy tinh khoảng \qty{0.5}{L}, một khăn dày, một kẹp trên giá và găng tay làm bếp.

*Các bước.*

1. Trước hết, kiểm tra đầu đo. Giữ nó trong hơi nước sát phía trên một ấm đang sôi mạnh, rồi đọc nó cùng áp suất của phòng. Ở \qty{100.80}{kPa}, số liệu NIST cho \qty{99.83}{°C} [@lemmon2026]. Ghi lại độ chênh và hiệu chỉnh mọi số đọc về sau theo nó.
2. Rót nước từ ấm vào bình, đặt bình trên khăn và cắm đầu đo vào. Chờ tới khi đầu đo chỉ gần \qty{91}{°C}.
3. Hút nước nóng vào xilanh rồi đẩy ra ba lần, để ống xilanh ấm lên. Sau đó hút \qty{10}{mL}, quay đầu xilanh lên trên và đẩy hết mọi bọt khí ra.
4. Cắm đầu xilanh vào ống nối, và dựng xilanh đầu hướng lên trong kẹp. Kéo pit-tông xuống với tốc độ khoảng \qty{2}{mL} mỗi giây. Quan sát nước.
5. Khi bọt bùng lên lần đầu, dừng lại và đọc áp suất, đầu đo trong bình và vạch chia trên xilanh. Làm việc này trong vòng nửa phút kể từ lúc hút nước.
6. Đẩy pit-tông về từ từ. Bọt hơi nước biến mất ngay, còn bọt không khí thì ở lại. Nếu có bọt ở lại, đổ hết nước trong xilanh và làm lại lần đọc này.
7. Đổ nước trong xilanh vào bồn rửa. Lặp lại các bước 3 tới 6 mỗi khi bình nguội đi khoảng \qty{2.5}{K}, xuống tới khoảng \qty{78}{°C}.

Vì sao dừng ở gần \qty{78}{°C}? Không khí trong chai quyết định cú kéo hạ áp suất xuống thấp được tới đâu. Với \qty{31.5}{mL} không khí ẩn và \qty{50}{mL} khoảng khí ở cuối thang chia, áp suất chỉ giảm tới \qty{39.0}{kPa}. Đó là áp suất hơi bão hoà ở \qty{75.2}{°C}, nên nước nguội hơn không sôi. Giới hạn không nằm ở cảm biến, vì BMP280 đo được tới \qty{30}{kPa} [@bosch2021bmp280].

::: safety
Nước gần \qty{90}{°C} gây bỏng trong một giây, và hơi nước từ ấm cũng vậy. Đeo găng tay, cầm đầu đo ở phần dây cáp trong bước 1, cầm xilanh ở thân ống và giữ đầu xilanh hướng ra xa người khác. Đặt bình trên khăn ở chỗ không bị va đổ, và để trẻ em cùng vật nuôi tránh xa. Gần cuối cú kéo, không khí đẩy pit-tông trở lại với lực khoảng \qty{30}{N}. Hãy để nó về từ từ, đừng bao giờ buông tay. Giữ Arduino và cáp của nó tránh xa nước. Xilanh nhựa mềm ra ở trên khoảng \qty{100}{°C}, nên đừng bao giờ thả xilanh vào ấm đang sôi.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong @tbl:phs-lab-boil là số đọc mô phỏng, không phải kết quả đo thật. Chúng được tạo cho một căn phòng ở \qty{21.0}{°C} và \qty{100.80}{kPa}, với thể tích ẩn \qty{31.5}{mL} tìm được trong @lab:gas-syringe-count. Nước trong xilanh lạnh hơn nước trong bình \qty{0.9}{K}, vì nó mất nhiệt cho lớp nhựa. Nước sôi ở áp suất hơi bão hoà theo số liệu NIST [@lemmon2026], và mỗi áp suất có sai số ngẫu nhiên 0,4 %.

| bình (°C) | $p$ (kPa) | vạch chia (mL) | $p_\mathrm{s}$ theo số liệu (kPa) |
| --- | --- | --- | --- |
| 90,2 | 67,94 | 25,2 | 70,72 |
| 87,7 | 62,13 | 29,6 | 64,27 |
| 85,1 | 56,01 | 35,2 | 58,10 |
| 82,6 | 50,68 | 41,2 | 52,63 |
| 80,2 | 46,27 | 47,1 | 47,80 |
| 77,9 | 41,95 | 54,2 | 43,53 |

: Áp suất lúc có những bọt đầu tiên, số đọc trên vạch chia lúc ấy, và áp suất hơi bão hoà theo số liệu ở nhiệt độ của bình [@lemmon2026]. Số đọc mô phỏng. {#tbl:phs-lab-boil}

*Đường cong.* @fig:phs-lab-readings (a) vẽ các số đọc cùng đường của số liệu. Chúng theo đúng dáng của đường, nhưng điểm nào cũng nằm dưới nó, với tỉ số từ 0,961 tới 0,968. Tỉ số trung bình là 0,964, nên các số đọc thấp hơn 3,6 %. Gần \qty{84}{°C}, áp suất hơi bão hoà tăng 3,90 % cho mỗi kelvin. Vì thế khoảng chênh 3,6 % ứng với khoảng chênh \qty{0.9}{K} về nhiệt độ. Nước trong xilanh lạnh hơn nước trong bình, và bản thân đầu đo chỉ chính xác tới \qty{0.5}{K} [@maxim2019ds18b20]. Một áp kế gắn với xilanh là một nhiệt kế khá tốt.

*Ẩn nhiệt.* Theo @eq:bol-cc, $\ln p$ là một đường thẳng theo $1/T$ với độ dốc $-LM/R$. Hình (b) của @fig:phs-lab-readings vẽ sáu điểm, với $T$ lấy từ bình. Một đường bình phương tối thiểu khớp với chúng có độ dốc \qty{-5006(36)}{K}, và các điểm tản quanh nó 0,29 %. Do đó
$$ L = \frac{5006 \times 8.314}{0.018015} = \qty{2.31e6}{J/kg} , $$
với sai số \qty{0.02e6}{J/kg}. Số liệu NIST cho \qty{2297.89}{kJ/kg} ở \qty{84}{°C} [@lemmon2026], thấp hơn 0,5 %. Dời cả sáu nhiệt độ đi \qty{0.9}{K} chỉ làm độ dốc đổi 0,5 %, vì đường thẳng phụ thuộc vào hiệu nhiệt độ. Chính dạng lí tưởng, khớp với số liệu ở cùng sáu nhiệt độ, cho \qty{2.323}{MJ/kg}, cao hơn 1,1 % (@sec:phs-clapeyron). Sáu số đọc khó lòng thấy được một sai số nhỏ như thế.

*Cú kéo.* Trước khi nước sôi, số đọc trên vạch chia cho biết không khí đã tràn ra bao xa. Với $V_\mathrm{d} = \qty{31.5}{mL}$ và \qty{10}{mL} nước, lúc đầu không khí chiếm $V_\mathrm{d}$, về sau chiếm $V_\mathrm{d} + V_\mathrm{s} - \qty{10}{mL}$. Trong một căn phòng ở \qty{100.80}{kPa}, định luật Boyle cho số đọc mà tại đó áp suất đạt $p$:
$$ V_\mathrm{s} = \qty{10}{mL} + V_\mathrm{d} \left(\frac{\qty{100.80}{kPa}}{p} - 1\right) . $$ {#eq:phs-lab-pull}
Với \qty{67.94}{kPa}, giá trị này là \qty{25.2}{mL}, như trong @tbl:phs-lab-boil. Vậy nước không chọn chỗ bọt bắt đầu. Không khí trong chai chọn, còn nước chỉ quyết định áp suất.

Phương trình này bỏ qua một điều. Trước khi sôi, nước nóng đã tỏa một ít hơi vào khoảng không khí phía trên, và hơi ấy làm áp suất tăng thêm. Vì thế pit-tông thật phải đi xa hơn phương trình cho biết, và càng xa hơn nếu kéo chậm. Nếu nước nguội nhất không sôi trước khi hết thang chia, hãy dùng một chai nhỏ hơn.

::: figure fig:phs-lab-readings {fig=t1-12-lab-readings width=1}
Số đọc mô phỏng của @lab:phs-syringe-boil. (a) Áp suất lúc có những bọt đầu tiên theo nhiệt độ của bình, vẽ bằng chấm. Đường cong là áp suất hơi bão hoà theo số liệu NIST [@lemmon2026]. (b) Lôgarit của áp suất theo $1/T$, cùng đường bình phương tối thiểu. Độ dốc của nó cho $L = \qty{2.31(2)}{MJ/kg}$.
:::

::: check chk:phs-syringe-lab
1. Vì sao phải đẩy hết mọi bọt khí ra trước khi nối đầu xilanh với ống?
2. Ở bước 6, làm sao phân biệt bọt hơi nước với bọt không khí?
3. Dùng @eq:phs-lab-pull để kiểm tra số đọc trên vạch chia ở hàng thứ hai của @tbl:phs-lab-boil.
4. Vì sao dời mọi nhiệt độ đi \qty{0.9}{K} hầu như không làm đổi ẩn nhiệt tìm từ phép khớp?
:::
