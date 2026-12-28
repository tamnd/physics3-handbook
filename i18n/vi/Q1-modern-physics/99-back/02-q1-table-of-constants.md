---
title: Các hằng số
source: content/Q1-modern-physics/99-back/02-q1-table-of-constants.md
source_hash: "e4e3ad3a"
translator: agent
reviewed_by: ""
---

Bảng này cho các hằng số mà cuốn sách dùng, với đầy đủ các chữ số của chúng. Các giá trị lấy từ `constants.yaml`, cũng là tệp cho các giá trị trong văn bản (@sec:q1-how-to-use). Một giá trị chính xác không có độ bất định. Với một giá trị đo được, các chữ số trong ngoặc là độ bất định chuẩn của các chữ số cuối.

## Chính xác theo định nghĩa của SI

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| tốc độ ánh sáng trong chân không | $c$ | $\const[full]{c}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Planck | $h$ | $\const[full]{h}$ | Tài liệu SI, ấn bản 9, 2019 |
| điện tích nguyên tố | $e$ | $\const[full]{e}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Boltzmann | $k_\mathrm{B}$ | $\const[full]{k_B}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Avogadro | $N_\mathrm{A}$ | $\const[full]{N_A}$ | Tài liệu SI, ấn bản 9, 2019 |
| hằng số Planck rút gọn | $\hbar$ | $\const[full]{hbar}$ | CODATA 2022, từ giá trị chính xác của $h$ trong SI |

Từ năm 2019, SI cố định giá trị của $h$, và cùng với nó là kilôgam. Vì vậy hằng số Planck của Chương 4 có một giá trị chính xác để so sánh. Ngày nay một phép đo hằng số này kiểm tra dụng cụ đo và mô hình của nó.

## Chính xác, suy từ các hằng số trên

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| hằng số khí | $R$ | $\const[full]{R}$ | CODATA 2022, $R = N_\mathrm{A}k_\mathrm{B}$ |
| hằng số Stefan-Boltzmann | $\sigma$ | $\const[full]{sigma}$ | CODATA 2022 |
| hằng số Wien | $b$ | $\const[full]{b}$ | CODATA 2022 |

Các hằng số này suy ra từ các hằng số chính xác bằng những công thức chính xác, nên chúng cũng chính xác. Chương 3 suy ra $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$ từ định luật Planck (@sec:bbr-integrals). Chương này cũng tìm được $b = hc/(x\,k_\mathrm{B})$, trong đó $x = 4{,}965$ là nghiệm của $x = 5(1 - e^{-x})$.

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
| magneton Bohr | $\mu_\mathrm{B}$ | $\const[full]{mu_B}$ | CODATA 2022 |

Hằng số Rydberg là hằng số chính xác nhất trong bảng, tới khoảng một phần $10^{12}$ (@sec:bhr-rydberg-constant). Vì $h$ và $c$ là chính xác, khối lượng electron tính bằng kilôgam suy ra từ nó và từ $\alpha$, theo $m_\mathrm{e} = 2hR_\infty/(\alpha^2c)$. Vì vậy độ bất định tương đối của $m_\mathrm{e}$, $3{,}1 \times 10^{-10}$, lớn cỡ gấp đôi độ bất định tương đối của $\alpha$.

## Chính xác theo quy ước

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| khí quyển chuẩn | $p_\mathrm{atm}$ | $\const[full]{atm}$ | CODATA 2022 |
| gia tốc rơi tự do ở bề mặt Trái Đất, một giá trị điển hình | $g$ | $\const[full]{g}$ | $g_\mathrm{n} = \const[full]{g_n}$ của CODATA 2022, làm tròn đến 3 chữ số |

## Thiên văn học

| Hằng số | Kí hiệu | Giá trị | Nguồn |
| --- | --- | --- | --- |
| đơn vị thiên văn | $\mathrm{au}$ | $\const[full]{au}$ | IAU 2012, Nghị quyết B2 |
| bán kính danh định của Mặt Trời | $R_\odot$ | $\const[full]{R_sun}$ | IAU 2015, Nghị quyết B3 |

Một giá trị danh định là chính xác theo quy ước. Nó là một đơn vị của thiên văn học, chứ không phải một phép đo Mặt Trời.
