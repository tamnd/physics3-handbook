---
title: Đơn vị và hằng số
source: content/B1-physics-of-everyday-things/99-back/03-b1-units-and-constants.md
source_hash: "04fef362"
translator: agent
reviewed_by: ""
---

Nhà bếp, đường phố và phòng khám có những đơn vị riêng bên cạnh SI. Trang này cho mỗi đơn vị của đời sống mà cuốn sách gặp theo đơn vị SI. Sau đó là các hằng số mà cuốn sách dùng, với đầy đủ các chữ số của chúng. Giá trị của các hằng số lấy từ `constants.yaml`, cũng là tệp cho các giá trị trong văn bản (@sec:b1-how-to-use). Một giá trị chính xác không có độ bất định.

## Các đơn vị của đời sống

| Đơn vị | Kí hiệu | Giá trị SI | Nơi cuốn sách gặp nó |
| --- | --- | --- | --- |
| độ C | $\mathrm{°C}$ | số đọc $\theta$ ứng với nhiệt độ $\theta + \qty{273.15}{K}$; chính xác | nhà bếp và thời tiết, các chương 4, 6, 7 và 11 |
| độ F | $\mathrm{°F}$ | số đọc $\theta_\mathrm{F}$ ứng với $(\theta_\mathrm{F} - 32)/1{,}8$ độ C; chính xác | thời gian nướng, chỉ số gió lạnh và chỉ số nhiệt ở Hoa Kỳ, các chương 4, 6 và 11 |
| kilôcalo | $\mathrm{kcal}$ | $\qty{4184}{J}$; chính xác | nhãn thực phẩm, Chương 4 |
| đương lượng chuyển hóa | $\mathrm{MET}$ | $\qty{1}{kcal/(kg.h)} = \qty{1.162}{W/kg}$ | công suất của một hoạt động, Chương 4 (@eq:bdy-met) |
| milimét thủy ngân | $\mathrm{mmHg}$ | $\qty{133.322387415}{Pa}$; chính xác theo quy ước | huyết áp, Chương 4 |
| lít | $\mathrm{L}$ | $\qty{0.001}{m^3}$; chính xác | thể tích của nước và không khí |
| kilômét trên giờ | $\mathrm{km/h}$ | $1/3{,}6\ \mathrm{m/s} = \qty{0.2778}{m/s}$; chính xác theo định nghĩa của giờ | xe đạp, ô tô và gió, các chương 5, 11 và 12 |
| dặm trên giờ | $\mathrm{mph}$ | $\qty{0.44704}{m/s}$; chính xác | tốc độ chạy, chỉ số gió lạnh và các nghiên cứu về rủi ro, các chương 4 và 12 |
| inch | $\mathrm{in}$ | $\qty{25.4}{mm}$; chính xác | độ rộng của một dây đàn ghi ta và điểm ảnh của màn hình, các chương 9 và 10 |
| hectôpascan | $\mathrm{hPa}$ | $\qty{100}{Pa}$; chính xác | bản đồ thời tiết, Chương 11 |
| êlectron-vôn | $\mathrm{eV}$ | $\qty{1.602176634e-19}{J}$; chính xác | năng lượng của một phân tử hay một phôtôn, các chương 6 và 7 |
| đêxiben | $\mathrm{dB}$ | mức $20\log_{10}(p/p_0)$ với biên độ áp suất $p$, và $p_0 = \qty{20}{µPa}$ | độ to, Chương 9 (@eq:mus-decibel) |

Vài hệ thức xuất hiện đi xuất hiện lại. Tốc độ $\qty{100}{km/h}$ là $\qty{27.8}{m/s}$, và 30 dặm trên giờ là $\qty{48.3}{km/h}$. Một ngày ăn $\qty{2000}{kcal}$ là $\qty{8.37}{MJ}$, tức công suất trung bình $\qty{96.9}{W}$. Một độ biến thiên $\qty{1}{K}$ là một độ biến thiên $\qty{1}{°C}$, và là 1,8 độ F.

## Chính xác theo định nghĩa của SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| tốc độ ánh sáng trong chân không | $c$ | $\const[full]{c}$ | Tài liệu SI, ấn bản 9, 2019 [@bipm2019] |
| hằng số Planck | $h$ | $\const[full]{h}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Boltzmann | $k_\mathrm{B}$ | $\const[full]{k_B}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Avogadro | $N_\mathrm{A}$ | $\const[full]{N_A}$ | Tài liệu SI, ấn bản 9, 2019 |

## Chính xác, suy từ SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| hằng số khí | $R$ | $\const[full]{R}$ | CODATA 2022 [@mohr2025] |
| hằng số Stefan-Boltzmann | $\sigma$ | $\const[full]{sigma}$ | CODATA 2022 |

Hằng số khí bằng $N_\mathrm{A} k_\mathrm{B}$, còn $\sigma$ suy ra từ $c$, $h$ và $k_\mathrm{B}$, nên cả hai cũng chính xác. Các chữ số của chúng không bao giờ dừng, và bảng chỉ ghi đến chữ số thứ mười.

## Chính xác theo quy ước

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| gia tốc rơi tự do chuẩn | $g_\mathrm{n}$ | $\const[full]{g_n}$ | CODATA 2022 |
| khí quyển chuẩn | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| gia tốc rơi tự do ở bề mặt Trái Đất, một giá trị điển hình | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ làm tròn đến 3 chữ số |
| bán kính trung bình của Trái Đất | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | Hệ quy chiếu trắc địa 1980 [@moritz2000] |

Cuốn sách dùng $g$ cho một vật rơi hay một trọng lượng. Giá trị tại chỗ nằm giữa $\qty{9.78}{m/s^2}$ ở xích đạo và $\qty{9.83}{m/s^2}$ ở hai cực, nên một bài thực hành ở nhà chỉ dùng được ba chữ số. Chương 12 dùng $g_\mathrm{n}$, vì các phép thử va chạm và giới hạn của mũ bảo hiểm tính gia tốc theo đơn vị $g_\mathrm{n}$.
