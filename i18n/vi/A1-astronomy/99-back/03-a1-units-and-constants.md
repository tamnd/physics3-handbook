---
title: Đơn vị và hằng số
source: content/A1-astronomy/99-back/03-a1-units-and-constants.md
source_hash: "508519cd"
translator: agent:m1ch08
reviewed_by: ""
---

Thiên văn học giữ vài đơn vị riêng, vì mét quá nhỏ cho bầu trời. Trang này cho mỗi đơn vị đó theo đơn vị SI, rồi đến các hằng số mà cuốn sách dùng, với đầy đủ các chữ số của chúng. Giá trị của các hằng số lấy từ `constants.yaml`, cũng là tệp cho các giá trị trong văn bản (@sec:a1-how-to-use). Một giá trị chính xác không có độ bất định. Với một giá trị đo được, các chữ số trong ngoặc là độ bất định chuẩn của các chữ số cuối.

## Các đơn vị của thiên văn học

| Đơn vị | Kí hiệu | Giá trị SI | Định nghĩa |
| --- | --- | --- | --- |
| đơn vị thiên văn | $\mathrm{au}$ | $\const[full]{au}$ | chính xác, Nghị quyết B2 IAU 2012 [@iau2012] |
| parsec | $\mathrm{pc}$ | $\qty{3.085677581e16}{m}$ | $648\,000/\pi\ \mathrm{au} = \qty{206264.806}{au}$ |
| kiloparsec, megaparsec | $\mathrm{kpc}$, $\mathrm{Mpc}$ | $10^3$ và $10^6\ \mathrm{pc}$ | |
| năm ánh sáng | $\mathrm{ly}$ | $\qty{9460730472580800}{m}$ | quãng đường ánh sáng đi trong một năm Julius; chính xác |
| năm Julius | $\mathrm{yr}$ | $\qty{31557600}{s}$ | 365,25 ngày, mỗi ngày $\qty{86400}{s}$; chính xác |
| giây cung | $''$ | $\qty{4.84813681e-6}{rad}$ | $\pi/648\,000\ \mathrm{rad}$ |
| miligiây cung | $\mathrm{mas}$ | $\qty{4.84813681e-9}{rad}$ | $0.001''$ |
| electronvolt | $\mathrm{eV}$ | $\qty{1.602176634e-19}{J}$ | điện tích $e$ nhân với một vôn; chính xác |
| khối lượng Mặt Trời | $M_\odot$ | $\qty{1.98841(4)e30}{kg}$ | $(GM)_\odot/G$ |
| bán kính Mặt Trời | $R_\odot$ | $\const[full]{R_sun}$ | danh định, Nghị quyết B3 IAU 2015 [@prsa2016] |
| độ trưng Mặt Trời | $L_\odot$ | $\qty{3.828e26}{W}$ | danh định, Nghị quyết B3 IAU 2015 [@prsa2016] |
| khối lượng Trái Đất | $M_\oplus$ | $\qty{5.97217(13)e24}{kg}$ | $(GM)_\oplus/G$ |
| khối lượng Sao Mộc | $M_\mathrm{J}$ | $\qty{1.89812(4)e27}{kg}$ | $(GM)_\mathrm{J}/G$, với $(GM)_\mathrm{J} = \qty{1.2668653e17}{m^3/s^2}$ danh định [@prsa2016] |
| bán kính Sao Mộc | $R_\mathrm{J}$ | $\qty{7.1492e7}{m}$ | danh định, ở xích đạo [@prsa2016] |

Vài hệ thức xuất hiện đi xuất hiện lại. Một parsec bằng 3,2616 năm ánh sáng, và một năm ánh sáng bằng 63 241 đơn vị thiên văn. Một tỉ năm là $10^9$ năm Julius. Hằng số Hubble được cho theo $\mathrm{km\,s^{-1}\,Mpc^{-1}}$, và
$$ 1\ \mathrm{km\,s^{-1}\,Mpc^{-1}} = \qty{3.24078e-20}{s^{-1}} = \frac{1}{\qty{9.778e11}{yr}} . $$
Như vậy $H_0 = 70$ theo đơn vị này cho thời gian Hubble $977.8/70 = 14.0$ tỉ năm (@sec:bbg-age-and-fate).

Khối lượng của Mặt Trời, Trái Đất và Sao Mộc mang độ bất định của $G$, 22 phần triệu. Tích của chúng với $G$ được biết chính xác hơn nhiều, nên cuốn sách làm việc với $(GM)$ khi có thể.

## Chính xác theo định nghĩa của SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| tốc độ ánh sáng trong chân không | $c$ | $\const[full]{c}$ | Tài liệu SI, ấn bản 9, 2019 [@bipm2019] |
| hằng số Planck | $h$ | $\const[full]{h}$ | Tài liệu SI, ấn bản 9, 2019 |
| điện tích nguyên tố | $e$ | $\const[full]{e}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Boltzmann | $k_\mathrm{B}$ | $\const[full]{k_B}$ | Tài liệu SI, ấn bản 9, 2019 |

## Chính xác, suy từ SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| hằng số Planck rút gọn | $\hbar$ | $\const[full]{hbar}$ | CODATA 2022 [@mohr2025] |
| hằng số Stefan-Boltzmann | $\sigma$ | $\const[full]{sigma}$ | CODATA 2022 |
| hằng số Wien | $b$ | $\const[full]{b}$ | CODATA 2022 |

Ba hằng số này suy ra từ $c$, $h$ và $k_\mathrm{B}$, nên chúng cũng chính xác. Các chữ số của chúng không bao giờ dừng, và bảng chỉ ghi đến chữ số thứ mười.

## Đo được

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| hằng số hấp dẫn Newton | $G$ | $\const[full]{G}$ | CODATA 2022 |
| khối lượng electron | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| khối lượng proton | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |
| hằng số khối lượng nguyên tử | $m_\mathrm{u}$ | $\const[full]{m_u}$ | CODATA 2022 |

## Chính xác theo quy ước

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| khí quyển chuẩn | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| gia tốc rơi tự do ở bề mặt Trái Đất, một giá trị điển hình | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ của CODATA 2022, làm tròn đến 3 chữ số |
| đơn vị thiên văn | $\mathrm{au}$ | $\const[full]{au}$ | Nghị quyết B2 IAU 2012 |
| tham số khối lượng Mặt Trời danh định | $(GM)_\odot$ | $\const[full]{GM_sun}$ | Nghị quyết B3 IAU 2015 |
| bán kính Mặt Trời danh định | $R_\odot$ | $\const[full]{R_sun}$ | Nghị quyết B3 IAU 2015 |
| tham số khối lượng Trái Đất danh định | $(GM)_\oplus$ | $\const[full]{GM_E}$ | Nghị quyết B3 IAU 2015 |
| bán kính xích đạo danh định của Trái Đất | $R_\oplus$ | $\const[full]{R_E}$ | Nghị quyết B3 IAU 2015 |
| bán kính trung bình của Trái Đất | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | Hệ quy chiếu trắc địa 1980 [@moritz2000] |

Một giá trị danh định là một đơn vị cho thiên văn học, không phải một phép đo Mặt Trời hay Trái Đất. Bán kính thật của Mặt Trời khác $R_\odot$ vài phần mười nghìn. Bán kính thật của Trái Đất thay đổi từ xích đạo đến cực. Hãy dùng $\bar{R}_\oplus$ cho một Trái Đất tròn, và $R_\oplus$ cho một độ cao tính từ xích đạo.
