---
title: "Thực hành: đếm các phân tử trong một xilanh"
source: content/T1-thermal-physics/02-the-ideal-gas/06-gas-syringe-lab.md
source_hash: "a5e062dd"
translator: agent
reviewed_by: ""
---

Để kiểm tra định luật của mình, Boyle cần một ống thủy ngân cao hơn người. Liệu ta có kiểm tra được nó ngay trên bàn bếp không? Bài thực hành này làm được, chỉ với xilanh nhựa và cảm biến áp suất của @lab:tem-jar-zero đặt trong một cái lọ nhỏ (@fig:gas-lab-setup). Có điều cần để ý. Cảm biến nằm trong một túi khí mà thang chia của xilanh không cho thấy, giống ống nối trong @exr:gas-syringe-data. Các số đọc sẽ cho ta thể tích của túi khí ấy. Rồi định luật khí lí tưởng đếm số phân tử trong lượng khí bị nhốt.

::: figure fig:gas-lab-setup {fig=t1-02-lab-setup width=0.9}
Xilanh của @lab:gas-syringe-count, hình không theo tỉ lệ. Xilanh \qty{60}{mL} nối bằng ống ngắn với một lọ nhỏ, trong lọ có cảm biến áp suất BMP280. Cáp của cảm biến đi qua nắp, chỗ xuyên qua được bịt bằng epoxy, rồi nối đến Arduino. Không khí trong lọ và trong ống là thể tích ẩn $V_\mathrm{d}$, bị nhốt chung với không khí trong xilanh, $V_\mathrm{s}$.
:::

::: lab lab:gas-syringe-count (Định luật Boyle và số phân tử) {kind=home kit=maker}
*Mục tiêu.* Nhốt không khí trong xilanh và một lọ nhỏ. Đo áp suất của nó ở sáu số đọc trên thang chia của xilanh, từ \qty{10}{mL} đến \qty{60}{mL}, ở nhiệt độ phòng. Từ các số đọc, tìm thể tích ẩn của lọ, lượng khí bị nhốt và số phân tử trong đó.

*Dụng cụ.* Cần một xilanh nhựa \qty{60}{mL} có đầu Luer và một lọ thuốc bằng nhựa khoảng \qty{30}{mL} có nắp. Thêm khoảng \qty{5}{cm} ống silicon lắp khít vào đầu xilanh. Phần điện tử gồm bo mạch cảm biến áp suất BMP280 và đầu dò nhiệt DS18B20. Chúng chạy trên Arduino Uno hoặc ESP32, kèm cáp USB, dây nối và điện trở \qty{4.7}{k\Omega}. Ngoài ra cần keo epoxy, mũi khoan \qty{5}{mm} và một cái kẹp lò xo.

*Các bước.*

1. Khoan hai lỗ \qty{5}{mm} trên nắp lọ. Luồn bốn dây của BMP280 qua một lỗ để bo mạch treo trong lọ, còn ống silicon thì đẩy qua lỗ kia. Trám cả hai lỗ bằng epoxy ở hai mặt nắp, rồi để keo khô một ngày. Vặn nắp vào và bịt luôn mép nắp bằng một vòng epoxy.
2. Nối BMP280 với Arduino qua các chân I2C, còn đầu dò thì nối kèm điện trở \qty{4.7}{k\Omega}. Nạp chương trình in ra áp suất và nhiệt độ của đầu dò, cứ \qty{2}{s} một lần. Áp suất in theo kilôpascal với hai chữ số thập phân, ở chế độ lấy mẫu quá mức cao nhất của BMP280. Đặt đầu dò trên bàn cạnh xilanh để nó đo nhiệt độ phòng.
3. Đặt pit-tông ở vạch \qty{10}{mL}, đầu xilanh để hở ra phòng. Đọc áp suất phòng, $p_0$. Ấn đầu xilanh vào ống silicon. Thế là không khí đã bị nhốt.
4. Kéo pit-tông ra từ từ đến vạch \qty{20}{mL}. Đọc thang chia ở mép vòng đệm cao su đen, mắt nhìn vuông góc với xilanh. Giữ pit-tông tại đó bằng kẹp lò xo kẹp trên cần, tì vào đầu thân xilanh. Chờ đến khi áp suất thay đổi chưa tới \qty{0.02}{kPa} trong \qty{10}{s} thì ghi lại.
5. Đọc theo cách đó ở 30, 40, 50 và \qty{60}{mL}.
6. Đẩy pit-tông về \qty{10}{mL} và đọc áp suất sau \qty{5}{min}. Nếu số đọc cao hơn $p_0$ quá \qty{0.1}{kPa} thì không khí đã lọt vào. Hãy bịt lại các chỗ nối và làm lại từ đầu.
7. Làm thêm một lần: kéo pit-tông thật nhanh từ 50 đến \qty{60}{mL}, rồi theo dõi áp suất trong một phút.

Sao lại nạp xilanh ở \qty{10}{mL} rồi kéo ra, mà không đẩy vào? Vì BMP280 chỉ đọc được từ 30 đến \qty{110}{kPa} [@bosch2021bmp280]. Không khí ở áp suất phòng mà bị đẩy từ 60 xuống \qty{30}{mL} thì sẽ vượt dải đo này. Còn khi kéo từ 10 đến \qty{60}{mL}, áp suất vẫn trên \qty{40}{kPa}. Hãy cầm xilanh ở thân, đừng nắm quanh phần chứa khí, kẻo tay làm ấm không khí.

::: safety
Ở \qty{60}{mL}, không khí trong phòng đẩy pit-tông vào với lực khoảng \qty{30}{N}, bằng trọng lượng ba kilôgam. Để ngón tay tránh xa đường đi của cần pit-tông. Cho nó trở về từ từ, đừng bao giờ buông kẹp ra cho nó tự bật về. Khoan trên tấm ván, lọ giữ bằng kẹp chứ đừng cầm tay. Dùng epoxy trong phòng mở cửa sổ và tránh để keo dính vào da.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải kết quả đo. Chúng được tạo cho một căn phòng ở \qty{21.0}{°C} và \qty{100.80}{kPa}, với thể tích ẩn \qty{31.5}{mL}. Mỗi số đọc trên thang chia có sai số ngẫu nhiên \qty{0.15}{mL}, còn mỗi áp suất có sai số \qty{0.02}{kPa}.

| $V_\mathrm{s}$ (mL) | $p$ (kPa) | $p V_\mathrm{s}$ (kPa mL) |
| --- | --- | --- |
| 10 | 100,80 | 1008 |
| 20 | 80,79 | 1616 |
| 30 | 67,58 | 2027 |
| 40 | 58,29 | 2332 |
| 50 | 51,20 | 2560 |
| 60 | 45,53 | 2732 |

*Định luật Boyle sai?* Hãy nhìn cột cuối. Tích $p V_\mathrm{s}$ không hề không đổi mà tăng tới 2,7 lần. Kéo pit-tông từ 10 đến \qty{60}{mL} làm thể tích trên thang chia tăng 6 lần. Thế mà áp suất chỉ giảm 2,2 lần. Vậy thang chia không cho thấy hết lượng khí. Thêm thể tích ẩn $V_\mathrm{d}$ của lọ và ống vào thì định luật Boyle có dạng
$$ p (V_\mathrm{s} + V_\mathrm{d}) = nRT , $$
nên
$$ V_\mathrm{s} = nRT \cdot \frac{1}{p} - V_\mathrm{d} . $$ {#eq:gas-lab-line}
Đây là mẹo của bài thực hành. Vẽ theo $1/p$ thì số đọc trên thang chia nằm trên một đường thẳng. Hệ số góc của đường là $nRT$, còn tung độ gốc là $-V_\mathrm{d}$.

*Phép khớp.* Khớp đường thẳng với sáu điểm $V_\mathrm{s}$ theo $1/p$ bằng phương pháp bình phương tối thiểu (@fig:gas-lab-fit). Hệ số góc là \qty{4165(13)}{kPa mL}, tung độ gốc là \qty{-31.5(2)}{mL}. Các điểm lệch khỏi đường thẳng cỡ \qty{0.13}{mL}, đúng cỡ sai số khi đọc thang chia. Vậy thể tích ẩn là \qty{31.5(2)}{mL}, bằng nửa xilanh đầy. Giờ cộng nó vào từng số đọc. Tích $p (V_\mathrm{s} + V_\mathrm{d})$ bằng 4183, 4161, 4156, 4168, 4173 và \qty{4166}{kPa mL}, không đổi trong phạm vi 0,4 %. Rốt cuộc định luật Boyle vẫn đúng.

::: figure fig:gas-lab-fit {fig=t1-02-lab-fit width=1}
Số đọc mô phỏng của @lab:gas-syringe-count. (a) Áp suất theo số đọc trên thang chia của xilanh. Đường cong là định luật Boyle, khớp với thể tích ẩn \qty{31.5}{mL}. Đường nét đứt là định luật Boyle khi không có thể tích ẩn, đi qua số đọc đầu tiên. (b) Số đọc trên thang chia theo $1/p$ là một đường thẳng, cắt trục tại \qty{-31.5}{mL}.
:::

*Phép đếm.* Hệ số góc là $nRT$, nên biết nhiệt độ phòng thì tìm được lượng khí. Với $T = \qty{294.15}{K}$,
$$ n = \frac{\qty{4165}{kPa mL}}{\qty{8.314}{J/(mol.K)} \times \qty{294.15}{K}} = \frac{\qty{4.165}{J}}{\qty{2446}{J/mol}} = \qty{1.703e-3}{mol} , $$
vì một kilôpascal nhân một mililít là một milijun. Lượng khí bị nhốt chứa $N = n N_\mathrm{A} = 1{,}026 \times 10^{21}$ phân tử.

*Các sai số.* Phép đếm này chính xác đến đâu? Hệ số góc biết được đến 0,3 %. Đầu dò đo nhiệt độ phòng chính xác đến \qty{0.5}{K} [@maxim2019ds18b20], tức 0,17 % của $T$. BMP280 đo áp suất sai nhiều nhất \qty{0.1}{kPa} [@bosch2021bmp280], làm hệ số góc thay đổi 0,1 %. Cộng các sai số theo căn bậc hai của tổng bình phương thì $n$ chính xác đến 0,4 %, nên $N = (1{,}026 \pm 0{,}004) \times 10^{21}$.

*Rò khí.* Trong lúc đo, không khí có lọt vào không? Trở lại \qty{10}{mL}, áp suất sau \qty{5}{min} là \qty{100.84}{kPa}. Như vậy là cao hơn $p_0$ \qty{0.04}{kPa}, chưa tới hai lần sai số của một số đọc. Áp suất bên trong thấp hơn bên ngoài, nên nếu rò thì khí sẽ lọt vào và đẩy số đọc lên. Trong vài phút đo, sự rò khí làm $n$ thay đổi chưa tới 0,05 %.

*Kéo nhanh.* Khi kéo pit-tông thật nhanh từ 50 đến \qty{60}{mL}, áp suất lúc đầu thấp hơn giá trị ổn định khoảng \qty{1}{kPa}. Trong vòng nửa phút nó tăng trở lại giá trị ấy. Vì sao? Không khí đẩy pit-tông ra và sinh công, nên nó lạnh đi khi giãn nở. Sau đó nhiệt từ các thành truyền vào làm nó ấm lại. Chương 3 tính công này, còn Chương 4 tìm xem không khí lạnh đi bao nhiêu.

*Bài thực hành cho thấy gì.* Một xilanh và một cảm biến giá ba đô la đếm được $10^{21}$ phân tử với sai số 0,4 %. Phần còn lại do định luật khí lí tưởng và hằng số Avogadro lo. Thoạt đầu, bảng số trông như định luật Boyle bị sai. Thật ra đó là thể tích ẩn, và một đường thẳng vẽ đúng cách vừa làm lộ ra nó vừa đo được nó. Cũng mẹo này tìm được thể tích của bất kì khoang kín nào nối được với xilanh (@exr:gas-lab-bottle).
