---
title: Chiết suất và các vạch
source: content/E3-optics/99-back/02-e3-indices-and-lines.md
source_hash: "fbdfbd6b"
translator: agent
reviewed_by: ""
---

Hai bảng này gom các con số về ánh sáng và vật chất mà các chương dùng nhiều nhất. Bảng thứ nhất cho chiết suất của các vật liệu thông dụng ở ba vạch dùng để gọi tên độ tán sắc của một loại thủy tinh. Bảng thứ hai cho bước sóng của các vạch trong các bài thực hành và các ví dụ, trong không khí và trong chân không.

## Chiết suất của các vật liệu thông dụng

| Vật liệu | $n_\mathrm{F}$, \qty{486.13}{nm} | $n_\mathrm{d}$, \qty{587.56}{nm} | $n_\mathrm{C}$, \qty{656.27}{nm} | $V_\mathrm{d}$ | Nguồn |
| --- | --- | --- | --- | --- | --- |
| N-FK51A, thủy tinh crown tán sắc thấp | 1,49056 | 1,48656 | 1,48480 | 84,5 | [@schott2017catalogue] |
| N-BK7, thủy tinh crown thông dụng | 1,52238 | 1,51680 | 1,51432 | 64,2 | [@schott2014nbk7] |
| N-F2, thủy tinh flint | 1,63208 | 1,62005 | 1,61506 | 36,4 | [@schott2017catalogue] |
| N-SF11, thủy tinh flint nặng | 1,80651 | 1,78472 | 1,77596 | 25,7 | [@schott2017catalogue] |
| N-SF66, thủy tinh flint rất nặng | 1,95459 | 1,92286 | 1,91039 | 20,9 | [@schott2017catalogue] |
| silica nung chảy | 1,46313 | 1,45846 | 1,45637 | 67,8 | [@malitson1965] |
| nước ở \qty{20}{°C} | 1,33749 | 1,33340 | 1,33151 | 55,8 | [@daimon2007] |
| không khí ở \qty{15}{°C} và \qty{101325}{Pa} | 1,000279 | 1,000277 | 1,000276 | | [@edlen1966] |

: Chiết suất của các vật liệu thông dụng ở các vạch F, d và C, lấy từ các công thức Sellmeier đã khớp ở @sec:lim-dispersion như bộ dữ liệu `refractive-index` cho [@polyanskiy2024], và số Abbe $V_\mathrm{d}$ của @eq:lns-abbe. Chiết suất của thủy tinh là so với không khí, ở các bước sóng trong không khí. Chiết suất của nước và không khí là so với chân không, ở cùng các vạch. {#tbl:e3-indices}

Chiết suất của một loại thủy tinh so với chân không lớn hơn theo thừa số $n_\mathrm{air} = 1{,}000277$, làm đổi chữ số thập phân thứ tư. Các catalô thủy tinh dùng không khí làm chuẩn vì thấu kính làm việc trong không khí. Hai loại crown và ba loại flint trải khắp biểu đồ của @fig:lim-abbe từ đầu này đến đầu kia.

## Các vạch của các bài thực hành và các ví dụ

| Vạch | Trong không khí (nm) | Trong chân không (nm) | Chương |
| --- | --- | --- | --- |
| thủy ngân, tím, h | 404,6565 | 404,7708 | 12, 13 |
| thủy ngân, lam, g | 435,8335 | 435,9560 | 12, 13 |
| hiđrô, H$\beta$, vạch F | 486,135 | 486,271 | 3, 6, 12, 13 |
| thủy ngân, lục, e | 546,0750 | 546,2268 | 8, 12, 13 |
| thủy ngân, vàng | 576,9610 | 577,1210 | 8, 12 |
| thủy ngân, vàng | 579,0670 | 579,2276 | 8, 12, 13 |
| heli, vạch d | 587,5618 | 587,7246 | 3, 6, 12, 13 |
| natri, D2 | 588,9950 | 589,1582 | 8, 9, 12, 13 |
| natri, D1 | 589,5924 | 589,7558 | 8, 9, 12 |
| neon, vạch của laser heli-neon | 632,816 | 632,991 | 1, 5 đến 12 |
| hiđrô, H$\alpha$, vạch C | 656,279 | 656,460 | 3, 6, 12, 13 |
| heli, đỏ | 667,8151 | 667,9995 | 12 |

: Các vạch của cuốn sách. Bước sóng trong không khí là bước sóng của Cơ sở dữ liệu phổ nguyên tử NIST cho không khí tiêu chuẩn [@kramida2026], và bước sóng trong chân không suy ra từ đó bằng công thức Edlén cho chiết suất của không khí [@edlen1966]. {#tbl:e3-lines}

Các catalô thủy tinh lấy vạch F và vạch C ở \qty{486.1327}{nm} và \qty{656.2725}{nm}, cách các vạch hiđrô đo được vài phần nghìn nanômét, và @tbl:e3-indices dùng các giá trị này. Bước sóng trong không khí khác bước sóng trong chân không một lượng $(n_\mathrm{air} - 1)\lambda$, khoảng \qty{0.16}{nm} với ánh sáng vàng. Lượng này bằng một phần tư khoảng cách giữa hai vạch D, nên một máy quang phổ tách được hai vạch D phải nói rõ nó đọc loại bước sóng nào. Máy quang phổ DVD của @sec:grt-dvd-lab được chuẩn bằng các vạch trong không khí, nên nó đọc bước sóng trong không khí.
