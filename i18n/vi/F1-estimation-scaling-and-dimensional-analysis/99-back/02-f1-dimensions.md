---
title: Thứ nguyên của các đại lượng thường gặp
source: content/F1-estimation-scaling-and-dimensional-analysis/99-back/02-f1-dimensions.md
source_hash: "50d2d33c"
translator: agent
reviewed_by: ""
---

Bảng này cho thứ nguyên của các đại lượng hay gặp nhất trong cơ học, nhiệt học và điện học. Mỗi thứ nguyên là một tích các lũy thừa của các thứ nguyên cơ bản, như trong @eq:dim-product: $\mathsf{L}$ độ dài, $\mathsf{M}$ khối lượng, $\mathsf{T}$ thời gian, $\mathsf{I}$ cường độ dòng điện và $\Theta$ nhiệt độ. Hãy dùng bảng để kiểm tra một công thức bằng thứ nguyên của nó (@sec:dim-homogeneity) và để viết ma trận thứ nguyên của một bài toán (@sec:bpi-matrix). Kí hiệu trong bảng là kí hiệu thường dùng; một chương có thể cho một chữ cái nghĩa khác, và bảng kí hiệu của chương đó nói rõ điều này.

## Cơ học

| Đại lượng | Kí hiệu | Đơn vị SI | Thứ nguyên |
| --- | --- | --- | --- |
| độ dài | $L$ | m | $\mathsf{L}$ |
| khối lượng | $m$ | kg | $\mathsf{M}$ |
| thời gian | $t$ | s | $\mathsf{T}$ |
| góc | $\theta$ | rad | 1 |
| diện tích | $A$ | m² | $\mathsf{L}^{2}$ |
| thể tích | $V$ | m³ | $\mathsf{L}^{3}$ |
| tốc độ | $v$ | m/s | $\mathsf{L}\mathsf{T}^{-1}$ |
| gia tốc | $a$ | m/s² | $\mathsf{L}\mathsf{T}^{-2}$ |
| tần số | $f$ | Hz | $\mathsf{T}^{-1}$ |
| tần số góc | $\omega$ | rad/s | $\mathsf{T}^{-1}$ |
| khối lượng riêng | $\rho$ | kg/m³ | $\mathsf{M}\mathsf{L}^{-3}$ |
| lực | $F$ | N | $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ |
| động lượng | $p$ | kg m/s | $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$ |
| năng lượng, công | $E$, $W$ | J | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$ |
| công suất | $P$ | W | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$ |
| áp suất, ứng suất | $p$, $\sigma$ | Pa | $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ |
| độ cứng lò xo, sức căng mặt ngoài | $k$, $\gamma$ | N/m | $\mathsf{M}\mathsf{T}^{-2}$ |
| độ nhớt | $\eta$ | Pa s | $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$ |
| độ nhớt động học, hệ số khuếch tán | $\nu$, $D$ | m²/s | $\mathsf{L}^{2}\mathsf{T}^{-1}$ |
| hằng số hấp dẫn | $G$ | m³/(kg s²) | $\mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$ |
| hằng số Planck | $h$, $\hbar$ | J s | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-1}$ |

## Nhiệt học

| Đại lượng | Kí hiệu | Đơn vị SI | Thứ nguyên |
| --- | --- | --- | --- |
| nhiệt độ | $T$ | K | $\Theta$ |
| nhiệt lượng | $Q$ | J | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$ |
| nhiệt dung, hằng số Boltzmann | $C$, $k_\mathrm{B}$ | J/K | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}\Theta^{-1}$ |
| nhiệt dung riêng | $c$ | J/(kg K) | $\mathsf{L}^{2}\mathsf{T}^{-2}\Theta^{-1}$ |
| độ dẫn nhiệt | $\kappa$ | W/(m K) | $\mathsf{M}\mathsf{L}\mathsf{T}^{-3}\Theta^{-1}$ |

## Điện học

| Đại lượng | Kí hiệu | Đơn vị SI | Thứ nguyên |
| --- | --- | --- | --- |
| cường độ dòng điện | $I$ | A | $\mathsf{I}$ |
| điện tích | $q$ | C | $\mathsf{T}\mathsf{I}$ |
| hiệu điện thế | $V$ | V | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}$ |
| điện trở | $R$ | Ω | $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-2}$ |
| điện dung | $C$ | F | $\mathsf{M}^{-1}\mathsf{L}^{-2}\mathsf{T}^{4}\mathsf{I}^{2}$ |
| điện trường | $E$ | V/m | $\mathsf{M}\mathsf{L}\mathsf{T}^{-3}\mathsf{I}^{-1}$ |
| từ trường | $B$ | T | $\mathsf{M}\mathsf{T}^{-2}\mathsf{I}^{-1}$ |
| hằng số điện | $\varepsilon_0$ | F/m | $\mathsf{M}^{-1}\mathsf{L}^{-3}\mathsf{T}^{4}\mathsf{I}^{2}$ |

Mỗi dòng suy ra từ một định luật nối đại lượng đó với các đại lượng khác. Lực là khối lượng nhân gia tốc, hiệu điện thế là công suất chia cho cường độ dòng điện, và điện trở là hiệu điện thế chia cho cường độ dòng điện. @ex:dim-gravitation và @ex:dim-viscosity tìm hai dòng của bảng theo cách này. Khi gặp một đại lượng không có trong bảng, hãy tìm thứ nguyên của nó theo cùng cách đó, từ một định luật mà bạn tin cậy.
