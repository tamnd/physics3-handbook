---
title: Tóm tắt
source: content/E2-electronics/03-diodes/summary.md
source_hash: "ce1234c2"
translator: agent
reviewed_by: ""
---

- Điốt cho dòng điện đi theo một chiều, từ anốt sang catốt, và chặn nó theo chiều kia. Đường đặc trưng của điốt khác xa một đường thẳng. Điốt 1N4148 cho $\qty{0.1}{mA}$ đi qua ở $\qty{0.49}{V}$ và $\qty{100}{mA}$ ở $\qty{0.87}{V}$, còn khi phân cực ngược ở $\qty{20}{V}$ thì dòng nhỏ hơn $\qty{25}{nA}$. Điốt không có điện trở theo nghĩa của một điện trở thông thường.
- Ba mô hình thay cho đường đặc trưng: công tắc lí tưởng, sụt áp cố định $V_\mathrm{F}$ cỡ $\qty{0.7}{V}$, và sụt áp kèm điện trở nối tiếp. Mô hình lí tưởng dùng tốt khi hiệu điện thế nguồn lớn gấp nhiều lần sụt áp. Chỗ gập của đường đặc trưng không phải là tính chất của điốt: nó dịch chuyển theo thang chia của đồ thị.
- Điốt là một lớp chuyển tiếp pn, nơi hai vùng silic pha tạp hai loại nguyên tử khác nhau gặp nhau. Một hàng rào điện tích chặn các hạt tải điện; điện áp thuận hạ thấp nó, còn điện áp ngược nâng nó lên. Ở điện áp ngược lớn, lớp chuyển tiếp bị đánh thủng.
- Định luật điốt là $I_\mathrm{D} = I_\mathrm{S}(\mathrm{e}^{V_\mathrm{D}/(nV_\mathrm{T})} - 1)$, với điện áp nhiệt $V_\mathrm{T} = k_\mathrm{B}T/e = \qty{25.7}{mV}$ ở $\qty{25}{°C}$. Dòng bão hoà $I_\mathrm{S}$ cỡ vài nanôampe, còn hệ số lí tưởng $n$ nằm giữa 1 và 2. Hệ số này được khớp cho từng loại điốt; 1N4148 cho $n = 2{,}0$ và $I_\mathrm{S} = \qty{6.8}{nA}$, kèm $\qty{0.2}{Ω}$ nối tiếp.
- Trên thang logarit của dòng điện, đường đặc trưng thuận là một đường thẳng. Mỗi khi dòng điện tăng mười lần, hiệu điện thế tăng thêm $n \times \qty{59.2}{mV}$, khoảng $\qty{0.12}{V}$ với 1N4148. Vì vậy điốt giữ hiệu điện thế gần như cố định trên một dải dòng điện rộng.
- Với thay đổi nhỏ quanh một điểm làm việc, điốt hoạt động như điện trở động $r_\mathrm{d} = nV_\mathrm{T}/I_\mathrm{D}$. Với 1N4148, giá trị này khoảng $\qty{51}{Ω}$ ở $\qty{1}{mA}$, và nhỏ hơn mười lần khi dòng điện lớn hơn mười lần.
- Ở dòng điện cố định, hiệu điện thế trên một điốt silic giảm khoảng $\qty{2}{mV}$ mỗi kelvin, vì $I_\mathrm{S}$ tăng nhanh theo nhiệt độ. Điốt là một nhiệt kế rẻ tiền, và một điốt tự làm nóng mình thì có số đo bị trôi.
- Mạch chỉnh lưu nửa chu kì cho qua một nửa của mỗi chu kì, với giá trị trung bình $V_\mathrm{p}/\pi$ nếu điốt là lí tưởng. Khi có tụ điện mắc sau, điốt phải chịu được điện áp ngược gần $2V_\mathrm{p}$. Mạch chỉnh lưu cầu gồm bốn điốt cho qua cả hai nửa chu kì, với hai lần sụt áp, và cho một đỉnh sau mỗi nửa chu kì.
- Tụ điện mắc song song với đầu ra nạp điện ở mỗi đỉnh và cấp dòng cho tải giữa các đỉnh. Với tụ lớn, điện áp gợn sóng là $\Delta V = I/(f_\mathrm{r}C)$, trong đó $f_\mathrm{r}$ là tần số các đỉnh: $\qty{1.0}{V}$ với $\qty{100}{mA}$ và $\qty{1000}{\mu F}$ ở $\qty{100}{Hz}$. Ước lượng này hơi lớn hơn giá trị thật một chút.
- Các điốt của mạch chỉnh lưu có tụ lọc chỉ dẫn điện thành những xung ngắn gần mỗi đỉnh, lớn gấp vài lần dòng tải. Các xung này làm nóng biến áp và đưa hoạ âm vào điện lưới.
- Bộ sạc điện thoại chỉnh lưu thẳng điện lưới vào một tụ lọc nguồn ở khoảng $\qty{300}{V}$. Nó băm điện áp này ở khoảng $\qty{100}{kHz}$ qua một biến áp nhỏ lõi ferit, rồi chỉnh lưu lần nữa bằng một điốt nhanh. Hồi tiếp qua một bộ ghép quang giữ đầu ra ở $\qty{5}{V}$.
- Bộ sạc nhỏ gọn vì biến áp cần tích số vòng dây với tiết diện lõi tỉ lệ với $1/(fB_0)$, nên ở $\qty{100}{kHz}$ tích này nhỏ hơn khoảng 330 lần so với ở $\qty{50}{Hz}$. Không bao giờ được mở bộ sạc, vì tụ lọc nguồn có thể còn giữ nửa jun ở hơn $\qty{300}{V}$ sau khi đã rút phích cắm.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_\mathrm{D}$ | dòng điện qua điốt, từ anốt sang catốt | @sec:dio-one-way |
| $V_\mathrm{D}$ | hiệu điện thế trên điốt, điện thế anốt trừ điện thế catốt | @sec:dio-one-way |
| $V_\mathrm{F}$ | sụt áp thuận cố định của điốt trong một mô hình đơn giản | @sec:dio-one-way |
| $I_\mathrm{S}$ | dòng bão hoà của điốt | @sec:dio-shockley |
| $n$ | hệ số lí tưởng của điốt | @sec:dio-shockley |
| $V_\mathrm{T}$ | điện áp nhiệt, $k_\mathrm{B}T/e$ | @sec:dio-shockley |
| $r_\mathrm{d}$ | điện trở động của điốt, $nV_\mathrm{T}/I_\mathrm{D}$ | @sec:dio-shockley |
| $V_\mathrm{p}$ | giá trị đỉnh của điện áp xoay chiều cấp cho mạch chỉnh lưu | @sec:dio-rectifiers |
| $f_\mathrm{r}$ | tần số các đỉnh ở đầu ra của mạch chỉnh lưu | @sec:dio-rectifiers |
