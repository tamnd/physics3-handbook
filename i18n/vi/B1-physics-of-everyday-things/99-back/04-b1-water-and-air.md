---
title: Nước và không khí
source: content/B1-physics-of-everyday-things/99-back/04-b1-water-and-air.md
source_hash: "80bf6f7a"
translator: agent
reviewed_by: ""
---

Nước và không khí có mặt trong gần như mọi chương của cuốn sách. Trang này gom các giá trị mà các chương dùng, cùng các chương dùng chúng và nguồn của mỗi giá trị. Các giá trị ứng với $\qty{20}{°C}$ và $\qty{101.325}{kPa}$, trừ khi dòng đó ghi khác. Mỗi nguồn nêu độ bất định riêng của nó. Với các giá trị ở đây, độ bất định nhiều nhất khoảng 1 phần trăm, nhỏ hơn hẳn sai số của một bài thực hành ở nhà.

## Nước

| Tính chất | Giá trị | Chương | Nguồn |
| --- | --- | --- | --- |
| khối lượng riêng $\rho$ | $\qty{998.2}{kg/m^3}$ | 6, 8 | [@lemmon2026; @wagner2002] |
| nhiệt dung riêng $c_p$ | $\qty{4184}{J/(kg.K)}$ | 6, 7 | [@lemmon2026; @wagner2002] |
| độ dẫn nhiệt $k$ | $\qty{0.598}{W/(m.K)}$ | 6 | [@lemmon2026; @iapws2011cond] |
| hệ số khuếch tán nhiệt $D = k/(\rho c_p)$ | $\qty{1.43e-7}{m^2/s}$ | 6 | từ ba dòng trên |
| độ nhớt $\eta$ | $\qty{1.00e-3}{Pa.s}$ | 8 | [@huber2009] |
| sức căng mặt ngoài $\gamma$ | $\qty{0.0727}{N/m}$ | 8 | [@iapws2014] |
| áp suất hơi bão hòa $p_\mathrm{s}$ | $\qty{2.34}{kPa}$ | 4, 7, 11 | [@lemmon2026; @iapws2018] |
| nhiệt hóa hơi riêng $L_\mathrm{v}$ | $\qty{2454}{kJ/kg}$ | 8, 11 | [@lemmon2026; @iapws2003unc] |
| chiết suất $n$, ánh sáng vàng | 1,333 | 10 | [@daimon2007] |
| chiết suất $n$, từ $\qty{700}{nm}$ đến $\qty{400}{nm}$ | 1,3305 đến 1,3436 | 10 | [@daimon2007] |

Một số giá trị thuộc về trạng thái khác.

- Ở $\qty{101.325}{kPa}$, nước sôi ở $\qty{99.97}{°C}$. Ở $\qty{100}{°C}$, $L_\mathrm{v} = \qty{2256}{kJ/kg}$, $\gamma = \qty{0.0589}{N/m}$, và $p_\mathrm{s}$ tăng $\qty{3.62}{kPa}$ cho mỗi kelvin (các chương 6 và 7) [@lemmon2026].
- Nước đá nóng chảy ở $\qty{0}{°C}$ với $L_\mathrm{f} = \qty{333.4}{kJ/kg}$ [@feistel2006], và Chương 7 làm tròn thành $\qty{334}{kJ/kg}$. Nước đá ở $\qty{0}{°C}$ có khối lượng riêng $\qty{916.7}{kg/m^3}$ [@haynes2016], còn nước ở $\qty{0.01}{°C}$ có $\qty{999.79}{kg/m^3}$ [@lemmon2026].
- Từ $\qty{0}{°C}$ đến $\qty{50}{°C}$, công thức Magnus $p_\mathrm{s} = \qty{6.1094}{hPa} \times \exp\bigl(17{,}625\,\theta/(243{,}04 + \theta)\bigr)$, với $\theta$ là số đọc theo độ C, cho $p_\mathrm{s}$ sai không quá 0,26 phần trăm (Chương 11) [@alduchov1996].

Các mô hình của Chương 6 và Chương 7 làm tròn khối lượng riêng thành $\qty{1000}{kg/m^3}$, lệch chưa tới 0,2 phần trăm.

## Không khí

| Tính chất | Giá trị | Chương | Nguồn |
| --- | --- | --- | --- |
| khối lượng riêng $\rho$ của không khí khô | $\qty{1.204}{kg/m^3}$ | 1, 3, 4, 5, 8 | [@lemmon2000] |
| khối lượng riêng ở mực nước biển trong khí quyển chuẩn, $\qty{15}{°C}$ | $\qty{1.225}{kg/m^3}$ | 2, 7 | [@ussa1976] |
| khối lượng mol $M$ của không khí khô | $\qty{28.96}{g/mol}$ | 7, 11 | [@lemmon2000] |
| nhiệt dung riêng $c_p$ | $\qty{1006}{J/(kg.K)}$ | 4, 11 | [@lemmon2000] |
| tốc độ âm thanh trong không khí khô | $\qty{343.4}{m/s}$ | 9 | [@cramer1993] |
| chiết suất $n$ | 1,0003 | 10 | [@edlen1966] |
| gradien đoạn nhiệt khô $g/c_p$ | $\qty{9.76}{K/km}$ | 11 | [@wallace2006] |
| gradien nhiệt độ của khí quyển chuẩn | $\qty{6.5}{K/km}$ | 7 | [@ussa1976] |

Các chương làm tròn hai giá trị trong số này, thành $\qty{1.2}{kg/m^3}$ và $\qty{343}{m/s}$. Chương 11 lấy $c_p = 7R/(2M) = \qty{1005}{J/(kg.K)}$, giá trị của một khí lí tưởng có phân tử hai nguyên tử. Chương 7 lấy $M = \qty{0.0289644}{kg/mol}$, giá trị của khí quyển chuẩn [@ussa1976]. Không khí trong phòng còn chứa hơi nước, và một phân tử nước nhẹ hơn phân tử trung bình của không khí. Vì vậy không khí ẩm nhẹ hơn một chút, nhiều nhất 0,9 phần trăm ở $\qty{20}{°C}$.
