---
title: "Thực hành: một mạch RC và một mạch RLC"
source: content/F3-mathematical-methods-for-physics-i/13-second-order/06-sod-rlc-lab.md
source_hash: "0dd66d5d"
translator: agent
reviewed_by: ""
---

Bài thực hành này lắp hai mạch của Chương 12 và 13 trên một bảng mạch cắm và để một Arduino tạo bước nhảy điện áp rồi ghi lại đáp ứng. Mạch RC cho một hằng số thời gian; khi thêm một cuộn dây, mạch ngân lên, và sự tắt dần cùng chu kì của tiếng ngân cho $\gamma$ và $\omega_0$, mà @eq:sod-rlc-constants dự đoán từ các linh kiện.

::: lab lab:sod-rc-rlc (Một mạch RC và một mạch RLC) {kind=home kit=maker}
*Mục tiêu.* Tạo một bước nhảy điện áp trên một mạch RC và khớp hằng số thời gian của nó; sau đó tạo bước nhảy trên một mạch RLC, khớp tốc độ tắt dần và tần số của tiếng ngân, và so sánh chúng với $R/(2L)$ và $1/\sqrt{LC}$.

*Dụng cụ.* Một Arduino Uno hoặc một bản sao, cáp USB của nó và một máy tính xách tay. Một bảng mạch cắm và các dây nối. Các điện trở \qty{10}{kΩ}, \qty{100}{Ω} và hai điện trở \qty{47}{kΩ}. Một tụ hóa \qty{100}{\micro F} chịu được ít nhất \qty{16}{V}, một tụ màng \qty{0.10}{\micro F} có dung sai 5 phần trăm, và một cuộn dây \qty{100}{mH} có dung sai 10 phần trăm, chẳng hạn một cuộn cảm chân cắm. Một đồng hồ vạn năng.

*Các bước.*

1. Khi bảng mạch chưa cắm điện, đo các điện trở và cuộn dây bằng đồng hồ vạn năng ở thang ôm, và ghi lại các giá trị. Một cuộn dây \qty{100}{mH} loại này có điện trở vài chục ôm.
2. Lắp mạch RC của @fig:sod-lab-setup a: chân 8, điện trở \qty{10}{kΩ}, tụ hóa với chân $+$ hướng về điện trở và vạch sọc nối đất, và một dây từ chân $+$ tới đầu vào A0.
3. Viết một chương trình đặt chân 8 ở mức thấp trong \qty{10}{s} để xả tụ, sau đó đặt nó ở mức cao và đọc A0 mỗi \qty{50}{ms} trong \qty{3}{s}, và in ra mỗi số đọc. Một số đọc $n$ từ 0 đến 1023 ứng với điện áp $n \times \qty{5}{V}/1023$.
4. Cắm bảng mạch, chạy chương trình, và chép 61 số đọc vào một bảng tính. Rút điện bảng mạch.
5. Lắp mạch RLC của @fig:sod-lab-setup b: chân 8, điện trở \qty{100}{Ω}, cuộn dây và tụ màng xuống đất, với hai điện trở \qty{47}{kΩ} mắc nối tiếp song song với tụ và A0 ở điểm giữa của chúng. Đầu vào thấy một nửa điện áp của tụ, nên nó vẫn dưới \qty{5}{V} khi tiếng ngân vọt lố.
6. Sửa chương trình: đặt xung nhịp của bộ chuyển đổi ở \qty{1}{MHz} (bộ chia 16), đặt chân 8 ở mức cao, lấy 400 số đọc của A0 trong một vòng lặp chặt, rồi đặt chân 8 thành đầu vào, để tụ xả chậm qua \qty{94}{kΩ} và không bao giờ dao động xuống dưới không. Đo thời gian 400 số đọc bằng `micros()` và in ra khoảng thời gian trung bình cùng các số đọc.
7. Chạy chương trình, chép các số đọc, và nhân đôi mỗi điện áp để được điện áp của tụ. Lặp lại ba lần để thấy rằng tiếng ngân lặp lại.

::: safety
Chỉ cấp điện cho bảng mạch từ cổng USB của một máy tính xách tay, không bao giờ từ một bộ nguồn cắm tường. Không nối chân 5 V với đất. Giữ một điện trở ít nhất \qty{100}{Ω} mắc nối tiếp với chân 8 trong cả hai mạch. Một tụ hóa phải được đặt với vạch sọc nối đất và phải chịu được ít nhất \qty{16}{V}; nếu lắp ngược, nó có thể nóng lên và nổ. Tiếng ngân nâng tụ của mạch RLC lên gần \qty{9}{V} trong chốc lát, nên ở đó hãy dùng một tụ màng chịu được ít nhất \qty{50}{V}. Trước khi chạm vào hay di chuyển một tụ, hãy xả nó qua một điện trở \qty{1}{kΩ} trong vài giây.
:::
:::

::: figure fig:sod-lab-setup {fig=f3-13-lab-setup width=1}
(a) Mạch RC: chân 8 của Arduino, một điện trở \qty{10}{kΩ} và một tụ hóa \qty{100}{\micro F} xuống đất, với A0 ở tụ. (b) Mạch RLC: chân 8, một điện trở \qty{100}{Ω}, một cuộn dây \qty{100}{mH} và một tụ \qty{0.10}{\micro F} xuống đất, với hai điện trở \qty{47}{kΩ} song song với tụ và A0 ở điểm giữa của chúng.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ hai mạch với hằng số thời gian \qty{0.962}{s} cho mạch thứ nhất, và với $L = \qty{104}{mH}$, $C = \qty{0.098}{\micro F}$ và \qty{140}{Ω} trong vòng cho mạch thứ hai, nằm trong dung sai của các linh kiện; một nhiễu nửa đơn vị đếm được cộng vào mỗi số đọc và kết quả được làm tròn tới một đơn vị đếm nguyên. Đồng hồ vạn năng cho \qty{10.0}{kΩ}, \qty{100}{Ω} và \qty{38}{Ω} cho cuộn dây, nên theo đồng hồ vòng mạch có $R = \qty{138}{Ω}$. Hãy tự làm một lần đo và dùng các số của chính bạn.

Mạch RC, điện áp tính bằng vôn tại thời điểm tính bằng giây của hàng cộng với của cột:

| s | +0 | +0,05 | +0,10 | +0,15 | +0,20 | +0,25 | +0,30 | +0,35 | +0,40 | +0,45 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0,000 | 0,254 | 0,489 | 0,723 | 0,938 | 1,144 | 1,339 | 1,525 | 1,701 | 1,867 |
| 0,5 | 2,028 | 2,175 | 2,322 | 2,454 | 2,586 | 2,713 | 2,825 | 2,937 | 3,035 | 3,138 |
| 1,0 | 3,231 | 3,319 | 3,407 | 3,490 | 3,568 | 3,636 | 3,710 | 3,763 | 3,832 | 3,891 |
| 1,5 | 3,949 | 4,003 | 4,052 | 4,101 | 4,150 | 4,189 | 4,228 | 4,267 | 4,306 | 4,340 |
| 2,0 | 4,374 | 4,409 | 4,433 | 4,462 | 4,497 | 4,521 | 4,541 | 4,560 | 4,580 | 4,609 |
| 2,5 | 4,629 | 4,648 | 4,668 | 4,682 | 4,697 | 4,712 | 4,726 | 4,741 | 4,761 | 4,770 |
| 3,0 | 4,780 | | | | | | | | | |

*Khớp mạch RC.* Chân 8 và bộ chuyển đổi dùng chung 5 V của bảng mạch, nên điện áp cuối là \qty{5.000}{V} bất kể nguồn chính xác là bao nhiêu. Theo @eq:fod-rc-solution, $\ln(5 - V)$ nằm trên một đường thẳng có hệ số góc $-1/(RC)$. Đường bình phương tối thiểu qua các số đọc từ 0 đến \qty{2.5}{s}, nơi $5 - V$ vẫn còn lớn hơn 70 đơn vị đếm, có hệ số góc $\qty{-1.0384(8)}{s^{-1}}$, nên $\tau = \qty{0.9631(7)}{s}$ (@fig:sod-lab-fits a). Với $R = \qty{10.0}{kΩ}$ điều này cho $C = \qty{96.3}{\micro F}$, nằm trong 20 phần trăm dung sai mà các tụ như vậy được bán kèm.

*Tiếng ngân.* 400 số đọc mất \qty{6400}{\micro s}, mỗi số đọc \qty{16}{\micro s}. Điện áp của tụ vọt lố lên \qty{8.95}{V} và ngân quanh giá trị cuối $V_\mathrm{f} = \qty{4.990}{V}$, trung bình của 100 số đọc cuối (@fig:sod-lab-fits b). 20 lần cắt qua $V_\mathrm{f}$ của nó, tìm bằng một đoạn thẳng giữa hai số đọc ở hai bên, nằm trên một đường thẳng có hệ số góc \qty{318.08(15)}{\micro s} mỗi lần cắt, nửa chu kì, nên $T_\mathrm{d} = \qty{636.2(3)}{\micro s}$ và $\omega_\mathrm{d} = \qty{9877(5)}{s^{-1}}$. 14 cực trị của $\lvert V - V_\mathrm{f} \rvert$ trên \qty{0.20}{V}, từ \qty{3.96}{V} tại \qty{320}{\micro s} tới \qty{0.20}{V} tại \qty{4448}{\micro s}, cho một đường thẳng của $\ln\lvert V - V_\mathrm{f} \rvert$ với hệ số góc $-\gamma = \qty{-725.7(19)}{s^{-1}}$. Theo @eq:sod-damped-frequency, $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \qty{9903(5)}{s^{-1}}$, và $Q = \omega_0/(2\gamma) = 6{,}82$.

*Dự đoán.* Với các giá trị ghi trên linh kiện, @eq:sod-rlc-constants cho $\omega_0 = 1/\sqrt{(\qty{0.100}{H})(\qty{1.00e-7}{F})} = \qty{10000}{s^{-1}}$; điện trở \qty{94}{kΩ} song song với tụ làm nó dịch đi dưới 0,1 phần trăm. Độ cản có hai phần: $R/(2L) = \qty{138}{Ω}/\qty{0.200}{H} = \qty{690.0}{s^{-1}}$ từ vòng mạch, và $1/(2R_\mathrm{p}C) = \qty{53.2}{s^{-1}}$ từ điện trở \qty{94}{kΩ} song song với tụ, làm tụ xả như một chỗ rò, tổng cộng \qty{743.2}{s^{-1}}.

*Bài thực hành cho thấy gì.* Giá trị $\omega_0$ khớp được nằm dưới dự đoán 1,0 phần trăm và $\gamma$ nằm dưới 2,4 phần trăm, cả hai đều trong dung sai 10 phần trăm của cuộn dây và 5 phần trăm của tụ. Đọc theo chiều ngược lại, phép khớp đo các linh kiện: $L = R/\big(2(\gamma - \qty{53.2}{s^{-1}})\big) = \qty{102.6}{mH}$ và $C = 1/(L\omega_0^2) = \qty{0.0994}{\micro F}$. Tiếng ngân có hình dạng mà @eq:sod-complex-roots dự đoán, một hàm cosin bên trong một hàm mũ: các phần dư của đường thẳng qua lôgarit của các cực trị không quá 0,021, không lớn hơn một đơn vị đếm của bộ chuyển đổi ở các cực trị nhỏ nhất, và chúng không cong. Trong các số đọc mô phỏng này, hình dạng đã có sẵn; lần đo của chính bạn mới kiểm tra nó, và một độ cong trong các phần dư của một cuộn dây thật sẽ chỉ tới các tổn hao tăng theo dòng điện, trong lõi sắt của nó.

::: figure fig:sod-lab-fits {fig=f3-13-lab-fits width=1}
Các phép khớp của @lab:sod-rc-rlc với các số đọc mô phỏng. (a) $\ln(5 - V)$ cho mạch RC, với $V$ tính bằng vôn, từ 0 đến \qty{2.5}{s} (các chấm), và đường bình phương tối thiểu với $\tau = \qty{0.9631}{s}$. (b) Điện áp của tụ mạch RLC từ 0 đến \qty{3.2}{ms}, mỗi số đọc cách nhau \qty{16}{\micro s} (các chấm), giá trị cuối \qty{4.990}{V} (nét đứt) và đường bao $V_\mathrm{f} \pm A\,e^{-\gamma t}$ với $\gamma = \qty{725.7}{s^{-1}}$ từ phép khớp các cực trị (nét liền).
:::
