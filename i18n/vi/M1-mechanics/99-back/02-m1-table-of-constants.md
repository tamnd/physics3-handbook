---
title: Các hằng số
source: content/M1-mechanics/99-back/02-m1-table-of-constants.md
source_hash: "f45dc16f"
translator: agent
reviewed_by: ""
---

Bảng này cho các hằng số mà cuốn sách dùng, với đầy đủ các chữ số của chúng. Các giá trị lấy từ `constants.yaml`, cũng là tệp cho các giá trị trong văn bản (@sec:m1-constants). Một giá trị chính xác không có độ bất định. Với một giá trị đo được, các chữ số trong ngoặc là độ bất định chuẩn của các chữ số cuối.

## Chính xác theo định nghĩa của SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| tốc độ ánh sáng trong chân không | $c$ | $\const[full]{c}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Planck | $h$ | $\const[full]{h}$ | Tài liệu SI, ấn bản 9, 2019 |

## Đo được

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| hằng số hấp dẫn Newton | $G$ | $\const[full]{G}$ | CODATA 2022 |
| khối lượng electron | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| khối lượng proton | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |

## Chính xác theo quy ước

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| gia tốc rơi tự do chuẩn | $g_\mathrm{n}$ | $\const[full]{g_n}$ | CODATA 2022 |
| khí quyển chuẩn | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| gia tốc rơi tự do ở bề mặt Trái Đất, một giá trị điển hình | $g$ | $\const[full]{g}$ | $g_\mathrm{n}$ làm tròn đến 3 chữ số |

Giá trị địa phương của $g$ đi từ $\qty{9.78}{m/s^2}$ ở xích đạo đến $\qty{9.83}{m/s^2}$ ở hai cực (@fig:m1-g-latitude). Hãy dùng $g$ cho một vật rơi hoặc một trọng lượng, và chỉ dùng $g_\mathrm{n}$ cho định nghĩa của một đơn vị hoặc một chuẩn.

## Thiên văn học

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| đơn vị thiên văn | $\mathrm{au}$ | $\const[full]{au}$ | IAU 2012, Nghị quyết B2 |
| tham số khối lượng danh định của Mặt Trời | $(GM)_\odot$ | $\const[full]{GM_sun}$ | IAU 2015, Nghị quyết B3 |
| bán kính danh định của Mặt Trời | $R_\odot$ | $\const[full]{R_sun}$ | IAU 2015, Nghị quyết B3 |
| tham số khối lượng danh định của Trái Đất | $(GM)_\oplus$ | $\const[full]{GM_E}$ | IAU 2015, Nghị quyết B3 |
| bán kính xích đạo danh định của Trái Đất | $R_\oplus$ | $\const[full]{R_E}$ | IAU 2015, Nghị quyết B3 |

Một giá trị danh định là chính xác theo quy ước. Nó là một đơn vị cho thiên văn học, không phải một phép đo Mặt Trời hay Trái Đất. Tích $GM$ được biết chính xác hơn $G$ rất nhiều, nên cuốn sách cho khối lượng của Mặt Trời hay Trái Đất qua $GM$.

## Trắc địa

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| bán kính trung bình của Trái Đất | $\bar{R}_\oplus$ | $\const[full]{R_E_mean}$ | IUGG, Hệ quy chiếu Trắc địa 1980 [@moritz2000] |

Bán kính trung bình là $(2a + b)/3$, từ bán kính xích đạo $a$ và bán kính cực $b$ của elipxoit quy chiếu của Trái Đất. Nó chính xác theo quy ước, như một giá trị danh định. Hãy dùng nó cho một Trái Đất tròn, và dùng $R_\oplus$ cho độ cao so với xích đạo.
