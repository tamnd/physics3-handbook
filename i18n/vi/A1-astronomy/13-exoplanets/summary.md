---
title: Tóm tắt
source: content/A1-astronomy/13-exoplanets/summary.md
source_hash: 00000000
translator: agent:m1ch08
reviewed_by: ""
---

- Ngoại hành tinh. Một hành tinh của một ngôi sao khác là một ngoại hành tinh. Cho đến năm 1992 chưa có ngoại hành tinh nào được xác nhận, và nay đã biết hơn 6000. Gần như tất cả được tìm ra từ ánh sáng của ngôi sao của chúng, chứ không phải thấy trong ảnh.
- Sự lắc lư. Một ngôi sao và hành tinh của nó quay quanh khối tâm chung, và ngôi sao đi trên một vòng tròn nhỏ bán kính $a_\star = m a/(M + m)$ (@eq:exo-barycentre, @fig:exo-barycentre). Vận tốc xuyên tâm của nó dao động theo một đường sin với bán biên độ $K$ (@eq:exo-velocity-curve, @fig:exo-velocity-curve).
- Bán biên độ. $K = (2\pi G/P)^{1/3}\, m \sin i/(M + m)^{2/3}$ (@eq:exo-k). Sao Mộc làm Mặt Trời dao động với $\qty{12.5}{m/s}$ và Trái Đất với $\qty{0.089}{m/s}$ (@ex:exo-sun-k, @fig:exo-sun-wobble).
- Khối lượng tối thiểu. Đường cong vận tốc cho $m \sin i$, chứ không phải $m$ (@eq:exo-min-mass, @fig:exo-inclination). Với một nửa số quỹ đạo, $\sin i > 0.87$. 51 Pegasi b, tìm ra năm 1995, có $m \sin i = 0.48\,M_\mathrm{J}$ ở chỉ $\qty{0.053}{au}$ (@ex:exo-51peg, @fig:exo-51peg). Nó là Sao Mộc nóng đầu tiên.
- Độ chính xác. Các máy quang phổ đạt tới $\qty{1}{m/s}$, chưa tới một phần nghìn điểm ảnh, nhờ lấy trung bình hàng nghìn vạch trong một thiết bị ổn định.
- Các lần đi qua. Một hành tinh ở trước ngôi sao của nó làm ngôi sao mờ đi $\delta = (R_\mathrm{p}/R_\star)^2$ (@eq:exo-depth, @fig:exo-depth): 1 phần trăm với Sao Mộc và 84 phần triệu với Trái Đất (@ex:exo-depths). Bốn lần tiếp xúc đánh dấu lúc bắt đầu và kết thúc lần sụt (@fig:exo-transit).
- Thời gian và xác suất. Một lần đi qua chính giữa kéo dài khoảng $P R_\star/(\pi a)$, 13 giờ với Trái Đất (@eq:exo-duration). Chỉ phần $R_\star/a$ của các quỹ đạo có đi qua, 1 trên 215 với Trái Đất và 1 trên 11 với một Sao Mộc nóng (@eq:exo-chance, @ex:exo-chance, @fig:exo-chance).
- Sự tối rìa. Rìa của một ngôi sao tối hơn phần giữa, nên một lần sụt thật có đáy tròn và ở giữa sâu hơn $k^2$ (@fig:exo-limb).
- Khối lượng riêng của ngôi sao và của hành tinh. Hình dạng của lần sụt cho $a/R_\star$, và cùng với chu kì, nó cho khối lượng riêng của ngôi sao (@eq:exo-star-density). Với khối lượng từ sự lắc lư, bán kính cho khối lượng riêng của hành tinh (@ex:exo-radius).
- Kepler và TESS. Kepler đã theo dõi khoảng 150 000 ngôi sao trong một trường nhìn suốt bốn năm và tìm ra hơn 2600 hành tinh. TESS phủ phần lớn bầu trời theo các dải 27 ngày (@fig:exo-fields).

| Đại lượng | Ký hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| bán kính vòng tròn của ngôi sao | $a_\star$ | $m a/(M + m)$ | $\mathrm{m}$ |
| bán biên độ | $K$ | $(2\pi G/P)^{1/3}\, m \sin i/(M + m)^{2/3}$ | $\mathrm{m/s}$ |
| khối lượng tối thiểu | $m \sin i$ | $K (P/2\pi G)^{1/3} M^{2/3}$ | $\mathrm{kg}$ |
| độ sâu của lần đi qua | $\delta$ | $(R_\mathrm{p}/R_\star)^2$ | 1 |
| thời gian của lần đi qua | $T_{14}$ | $(P R_\star/\pi a) \sqrt{(1 + k)^2 - b^2}$ | $\mathrm{s}$ |
| xác suất của một lần đi qua | $p$ | $R_\star/a$ | 1 |
| khối lượng riêng của ngôi sao | $\rho_\star$ | $(3\pi/G P^2)(a/R_\star)^3$ | $\mathrm{kg/m^3}$ |
