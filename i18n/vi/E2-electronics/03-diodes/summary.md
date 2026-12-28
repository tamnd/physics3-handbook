---
title: Tóm tắt
source: content/E2-electronics/03-diodes/summary.md
source_hash: "78263b61"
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
- Điốt Zener được chế tạo để bị đánh thủng ở một hiệu điện thế thấp, chọn trước, và được dùng có chủ ý trong vùng ấy. Trong vùng đánh thủng, điện trở động của nó chỉ vài chục ôm. Mắc nối tiếp với một điện trở, nó thành một nguồn chuẩn đơn giản: BZX55C5V1 cấp từ $\qty{9.0}{V}$ qua $\qty{680}{Ω}$ chỉ dịch khoảng $\qty{50}{mV}$ khi pin giảm $\qty{1}{V}$.
- Dưới khoảng $\qty{5}{V}$, lớp chuyển tiếp bị đánh thủng do hiệu ứng đường hầm, còn trên khoảng $\qty{6}{V}$ là do thác lũ. Hai hiệu ứng thay đổi theo nhiệt độ theo hai chiều ngược nhau, và ở gần $\qty{5}{V}$ chúng gần như bù trừ nhau.
- LED phát sáng ở nơi electron lấp vào lỗ trống trong lớp chuyển tiếp. Đường đặc trưng của nó dốc như của mọi điốt, nên LED được cấp bằng dòng điện, đơn giản nhất là qua một điện trở mắc nối tiếp. Trên $\qty{5.0}{V}$, điện trở $\qty{330}{Ω}$ cho LED đỏ khoảng $\qty{10}{mA}$, và khi đó độ tản mát của điện áp thuận chỉ làm dòng điện đổi một phần tám.
- Điện áp thuận của LED đi theo màu của nó, $eV_\mathrm{F} \approx hc/\lambda$ với $hc = \qty{1240}{eV nm}$, sai lệch trong vòng vài phần mười vôn. LED đỏ cần khoảng $\qty{1.8}{V}$, LED xanh lục $\qty{2.4}{V}$, còn LED xanh lam ít nhất $\qty{2.6}{V}$.
- Điốt quang được phân cực ngược là một nguồn dòng, với dòng điện tỉ lệ với ánh sáng: BPW34 cho $\qty{75}{\mu A}$ ở $\qty{1}{klx}$. Một điện trở biến dòng điện ấy thành hiệu điện thế. Nếu để hở, điốt cho một hiệu điện thế chỉ tăng theo logarit của ánh sáng.
- Trong bài thực hành, một vi điều khiển đặt dòng điện qua điốt và đọc hiệu điện thế trên nó, từ vài micrôampe đến $\qty{2}{mA}$. Đường thẳng khớp với $\ln I_\mathrm{D}$ theo $V_\mathrm{D}$ cho $n$ và $I_\mathrm{S}$: trong bản ghi mô phỏng, $n = 2{,}04$ với 1N4148 và $1{,}89$ với LED đỏ.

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
| $V_\mathrm{Z}$ | điện áp Zener, hiệu điện thế trên điốt Zener khi bị đánh thủng | @sec:dio-zener-led |
| $r_\mathrm{z}$ | điện trở động của điốt Zener khi bị đánh thủng | @sec:dio-zener-led |
| $I_\mathrm{Z}$ | dòng điện ngược qua điốt Zener khi bị đánh thủng | @sec:dio-zener-led |
| $I_\mathrm{ph}$ | dòng điện do ánh sáng giải phóng trong điốt quang | @sec:dio-zener-led |
