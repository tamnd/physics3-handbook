---
title: Các hằng số
source: content/Q2-quantum-mechanics/99-back/02-q2-table-of-constants.md
source_hash: "17c99d38"
translator: agent
reviewed_by: ""
---

Đây là các hằng số đứng sau những con số của cuốn sách, với đầy đủ chữ số. Các giá trị lấy từ `constants.yaml`, cũng là tệp cho các giá trị trong bài (@sec:q2-how-to-use). Một giá trị chính xác không có độ bất định. Với một giá trị đo được, các chữ số trong ngoặc là độ bất định chuẩn của những chữ số cuối.

## Chính xác theo định nghĩa của SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| tốc độ ánh sáng trong chân không | $c$ | $\const[full]{c}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Planck | $h$ | $\const[full]{h}$ | Tài liệu SI, ấn bản 9, 2019 |
| điện tích nguyên tố | $e$ | $\const[full]{e}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Boltzmann | $k_\mathrm{B}$ | $\const[full]{k_B}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Planck rút gọn | $\hbar$ | $\const[full]{hbar}$ | CODATA 2022, từ giá trị chính xác của $h$ trong SI |

: Các hằng số chính xác. {#tbl:q2-exact}

Còn một con số chính xác nữa thuộc về chỗ này. Từ năm 1967, giây được định nghĩa bằng một vạch của xesi: tần số của nó là $\qty{9192631770}{Hz}$, không có độ bất định (@sec:tdp-pulses).

## Đo được

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| hằng số điện | $\varepsilon_0$ | $\const[full]{epsilon_0}$ | CODATA 2022 |
| khối lượng electron | $m_\mathrm{e}$ | $\const[full]{m_e}$ | CODATA 2022 |
| khối lượng proton | $m_\mathrm{p}$ | $\const[full]{m_p}$ | CODATA 2022 |
| khối lượng neutron | $m_\mathrm{n}$ | $\const[full]{m_n}$ | CODATA 2022 |
| hằng số khối lượng nguyên tử | $m_\mathrm{u}$ | $\const[full]{m_u}$ | CODATA 2022 |
| hằng số cấu trúc tinh tế | $\alpha$ | $\const[full]{alpha}$ | CODATA 2022 |
| hằng số Rydberg | $R_\infty$ | $\const[full]{R_inf}$ | CODATA 2022 |
| bán kính Bohr | $a_0$ | $\const[full]{a_0}$ | CODATA 2022 |
| manheton Bohr | $\mu_\mathrm{B}$ | $\const[full]{mu_B}$ | CODATA 2022 |

: Các hằng số đo được. {#tbl:q2-measured}

Hằng số Rydberg và bán kính Bohr ứng với một electron và một hạt nhân đứng yên. Với hiđrô, bạn cần khối lượng rút gọn $\mu = m_\mathrm{e}m_\mathrm{p}/(m_\mathrm{e} + m_\mathrm{p})$. Nó làm các mức của nguyên tử nông đi một phần 1837, và làm bán kính dài thêm cũng chừng ấy phần (@sec:hyd-one-particle).

## Những tổ hợp nên nhớ

| Tổ hợp | Giá trị | Dùng để tính |
| --- | --- | --- |
| $\hbar^2/(2m_\mathrm{e})$ | 0.03810 eV nm² | động năng của một electron từ số sóng của nó |
| $\hbar^2/m_\mathrm{e}$ | 0.07620 eV nm² | các giếng và các hộp |
| $e^2/(4\pi\varepsilon_0)$ | 1.4400 eV nm | năng lượng của hai điện tích nguyên tố |
| $hc$ | 1239.84 eV nm | năng lượng của một photon từ bước sóng của nó |
| $\hbar$ | 0.65821 eV fs | cỡ thời gian của một mức, độ rộng của một vạch |
| $\hbar^2/(2m_\mathrm{e}a_0^2)$ | 13.6057 eV | các năng lượng của nguyên tử |
| $k_\mathrm{B}T$ ở 300 K | 0.02585 eV | nhiệt làm được gì |
| $\mu_\mathrm{B}/h$ | 13.996 GHz trên mỗi tesla | một spin electron trong từ trường, chưa nhân thừa số 2 của spin |

: Các tổ hợp hằng số theo đơn vị vừa cỡ với nguyên tử, đã làm tròn. {#tbl:q2-combinations}
