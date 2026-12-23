---
title: "Thực hành: một cốc nguội dần"
source: content/F3-mathematical-methods-for-physics-i/12-first-order/07-fod-cooling-lab.md
source_hash: "40708ee1"
translator: agent
reviewed_by: ""
---

Bây giờ hãy đo trên một chiếc cốc thật. Với một nhiệt kế nhà bếp và đồ thị logarit của @sec:fod-limits, bạn tìm hằng số thời gian của cốc, đồng thời kiểm tra định luật làm nguội Newton. Nếu định luật đúng, mọi số đọc nằm trên một đường thẳng duy nhất. Vì vậy bạn khớp riêng phần đầu và phần cuối của lần đo, rồi xem hai độ dốc có phù hợp với nhau không.

::: lab lab:fod-cooling-mug (Một cốc nguội dần) {kind=home kit=kitchen}
*Mục tiêu.* Ghi nhiệt độ của một cốc nước nóng mỗi phút trong 40 phút, khớp $\ln(T - T_\mathrm{a})$ theo thời gian, và tìm hằng số thời gian cùng độ bất định từ 10 phút đầu và từ 20 phút cuối.

*Dụng cụ.* Một nhiệt kế nhà bếp có đầu đo đọc tới \qty{0.1}{°C}, một chiếc cốc, một ấm đun nước, đồng hồ bấm giờ của điện thoại, và giấy hoặc một bảng tính. Thêm một chiếc đĩa lót để đậy cốc trong @exr:fod-two-mugs.

*Các bước.*

1. Đặt cốc trên một mặt bàn vững, xa cửa sổ, lò sưởi và quạt. Giữ đầu đo trong không khí cạnh cốc trong một phút và ghi lại nhiệt độ phòng.
2. Rót nước từ ấm vào cốc, đến khi mặt nước còn cách miệng cốc \qty{2}{cm}.
3. Đặt đầu đo vào giữa khối nước, sâu \qty{2}{cm} dưới mặt nước, và cố định dây sao cho đầu đo không chạm thành cốc. Khuấy nhẹ một lần.
4. Khi số đọc giảm tới gần \qty{78}{°C}, bấm đồng hồ, và ghi số đọc tại mỗi phút tròn trong 40 phút. Không khuấy và không xê dịch cốc.
5. Đọc lại nhiệt độ phòng như ở bước 1. Lấy trung bình của hai số đọc nhiệt độ phòng làm $T_\mathrm{a}$. Lấy một nửa hiệu của chúng, hoặc \qty{0.2}{°C} nếu giá trị này lớn hơn, làm độ bất định.
6. Tính $\ln(T - T_\mathrm{a})$ cho mỗi số đọc và vẽ nó theo thời gian.
7. Khớp một đường thẳng với các phút từ 0 đến 10 và một đường thẳng khác với các phút từ 20 đến 40. Ghi mỗi độ dốc cùng độ bất định, tính từ độ phân tán của các điểm quanh đường thẳng [@taylor1997], và mỗi hằng số thời gian, bằng $-1$ chia cho độ dốc.

::: safety
Nước nóng gây bỏng. Đặt cốc trên một mặt bàn vững, bắt đầu đo dưới \qty{80}{°C}, và để dây nhiệt kế xa mép bàn, nơi tay người hay vật nuôi có thể vướng vào.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng tôi tính chúng theo mô hình cốc để hở của @eq:fod-evaporation với $\tau = \qty{40}{min}$, bắt đầu ở \qty{78.0}{°C}, trong một căn phòng ở \qty{21.4}{°C}. Sau đó chúng tôi cộng thêm nhiễu \qty{0.05}{°C} và làm tròn mỗi số đọc tới \qty{0.1}{°C}. Hai số đọc nhiệt độ phòng là \qty{21.3}{°C} và \qty{21.5}{°C}, nên $T_\mathrm{a} = \qty{21.4}{°C}$ với độ bất định \qty{0.2}{°C} của bước 5. Hãy tự đo một lần và dùng các số của chính bạn.

Nhiệt độ tính bằng \unit{°C}, tại số phút của hàng cộng với số phút của cột:

| phút | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 77,9 | 75,3 | 72,8 | 70,5 | 68,5 | 66,4 | 64,6 | 62,9 | 61,1 | 59,5 |
| 10 | 58,0 | 56,7 | 55,4 | 54,2 | 53,0 | 51,8 | 50,7 | 49,6 | 48,7 | 47,7 |
| 20 | 46,7 | 45,9 | 45,0 | 44,2 | 43,5 | 42,7 | 41,9 | 41,3 | 40,7 | 40,0 |
| 30 | 39,4 | 38,8 | 38,2 | 37,7 | 37,1 | 36,6 | 36,1 | 35,6 | 35,2 | 34,8 |
| 40 | 34,3 | | | | | | | | | |

*Các phép khớp.* Đường thẳng qua các phút từ 0 đến 10 có độ dốc $-0{,}04324 \pm 0{,}00036$ trên phút, và đường thẳng qua các phút từ 20 đến 40 có $-0{,}03366 \pm 0{,}00011$ trên phút. Với độ dốc $B$, hằng số thời gian là $-1/B$, có sai số $\sigma_B/B^2$: \qty{23.13(19)}{min} ở phần đầu và \qty{29.71(9)}{min} ở phần cuối. Nhiệt độ phòng cũng góp một sai số. Khi khớp lại với $T_\mathrm{a}$ ở \qty{21.2}{°C} và ở \qty{21.6}{°C}, các hằng số thời gian dịch đi $\pm\qty{0.10}{min}$ ở phần đầu và $\pm\qty{0.33}{min}$ ở phần cuối, nơi phần vượt nhỏ (@sec:fod-limits). Cộng theo căn bậc hai của tổng bình phương, $\tau = \qty{23.1(2)}{min}$ từ 10 phút đầu và \qty{29.7(3)}{min} từ 20 phút cuối.

*Bài thực hành cho thấy gì.* Hai hằng số thời gian chênh nhau \qty{6.6}{min}, gấp 16 lần sai số của hiệu, nên các số đọc này không theo một hàm mũ duy nhất. Một đường thẳng qua cả 41 số đọc cho \qty{27.55}{min}. Nhưng các phần dư phân tán 0,020, gấp năm đến bảy lần độ phân tán quanh mỗi đường thẳng ngắn, và chúng cong thành vòng cung (@fig:fod-lab-fit). Hằng số thời gian tăng khi nước nguội đi. Đó là dấu hiệu của một cách mất nhiệt tăng nhanh hơn phần vượt, như sự bay hơi (@fig:fod-lid).

Xu hướng này do chúng tôi đưa sẵn vào các số đọc: trong mô hình tạo ra chúng, hằng số thời gian tức thời là \qty{20.0}{min} ở \qty{80}{°C} và \qty{29.9}{min} ở \qty{40}{°C}. Chỉ chiếc cốc của chính bạn mới là phép thử thật. Nếu hai hằng số thời gian của bạn phù hợp với nhau trong phạm vi sai số, cốc tuân theo định luật Newton trong suốt lần đo. Nếu hằng số lúc đầu ngắn hơn, hãy đậy đĩa lót lên và đo lại (@exr:fod-two-mugs).

::: figure fig:fod-lab-fit {fig=f3-12-lab-fit width=1}
Các số đọc mô phỏng của @lab:fod-cooling-mug trong một căn phòng ở \qty{21.4}{°C}. (a) $\ln(T - T_\mathrm{a})$ theo thời gian, với $T$ tính bằng \unit{°C} (các chấm), đường thẳng bình phương tối thiểu qua các phút từ 0 đến 10 (nét đứt, \qty{23.13}{min}) và đường thẳng qua các phút từ 20 đến 40 (nét liền, \qty{29.71}{min}), mỗi đường được vẽ trên toàn bộ lần đo. (b) Các phần dư $r$ của một đường thẳng duy nhất qua cả 41 số đọc: một vòng cung, từ 0,055 ở đầu tới $-0{,}023$ ở giữa.
:::
