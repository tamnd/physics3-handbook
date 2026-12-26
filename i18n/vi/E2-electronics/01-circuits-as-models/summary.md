---
title: Tóm tắt
source: content/E2-electronics/01-circuits-as-models/summary.md
source_hash: "bbc6c674"
translator: agent
reviewed_by: ""
---

- Mô hình của một linh kiện là một quy tắc giữa dòng điện và hiệu điện thế của nó, cùng với phạm vi mà quy tắc đúng. Một điện trở tuân theo $V = IR$ khi nó còn nguội; một dây dẫn là $V = 0$, một mạch hở là $I = 0$.
- Một nguồn áp lí tưởng giữ hiệu điện thế $V_\mathrm{s}$ của nó với mọi dòng điện, và một nguồn dòng lí tưởng giữ dòng điện $I_\mathrm{s}$ của nó với mọi hiệu điện thế. Không nguồn thật nào làm được điều đó với mọi tải; mỗi mô hình đúng trong một phạm vi.
- Một cục pin được mô hình hoá bằng một nguồn lí tưởng $\mathcal{E}$ mắc nối tiếp với $r$. Hai số chỉ với hai tải cho cả hai con số. Mô hình đúng trong vài giây: bảng dữ liệu của pin Energizer 522 cho thấy điện lượng mà nó cấp giảm khi dòng điện tăng, và bảng đó hoàn toàn không cho điện trở trong.
- Đường tải $V = V_\mathrm{s} - IR$ của một nguồn đúng với mọi tải. Điểm làm việc là chỗ đường đặc trưng của tải cắt nó; cách này dùng được cả cho một bóng đèn hay một điốt, vốn không tuân theo định luật Ohm.
- Phương pháp điện thế nút lấy một nút làm nút gốc, ở điện thế không, và viết quy tắc nút ở mỗi nút khác với các điện dẫn $G = 1/R$, tính bằng simen. Các phương trình là $\mathsf{G}\mathbf{V} = \mathbf{I}$, với một ma trận đối xứng có thể viết bằng mắt.
- Một mạch tuyến tính gồm các điện trở và nguồn lí tưởng tuân theo sự chồng chất: mỗi điện thế nút là một tổng các phần, mỗi phần ứng với một nguồn, khi các nguồn áp khác được thay bằng dây dẫn và các nguồn dòng khác được thay bằng mạch hở.
- Một cầu Wheatstone đọc hiệu của hai mạch chia điện áp. Khi cân bằng, $R_1/R_2 = R_3/R_4$, nó chỉ không dù nguồn là gì; gần cân bằng, nó đọc một thay đổi nhỏ của một nhánh, khoảng $V_\mathrm{s}\delta/4$.
- Định lí Thévenin: nhìn từ hai cực, một mạng tuyến tính là một nguồn lí tưởng $V_\mathrm{Th}$ mắc nối tiếp với $R_\mathrm{Th}$. Khi đó $V_\mathrm{Th} = V_\mathrm{oc}$, điện áp hở mạch, và $R_\mathrm{Th} = V_\mathrm{oc}/I_\mathrm{sc}$, hoặc là điện trở khi các nguồn được đặt bằng không, hoặc là hệ số góc tìm từ hai tải.
- Một vôn kế có điện trở vào $R_\mathrm{m}$ đọc thấp đi theo tỉ lệ $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{m})$. Một tải $R_\mathrm{L}$ lấy công suất lớn nhất, $V_\mathrm{Th}^2/(4R_\mathrm{Th})$, khi $R_\mathrm{L} = R_\mathrm{Th}$, và khi đó một nửa công suất bị mất bên trong.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_\mathrm{s}$ | hiệu điện thế của một nguồn áp lí tưởng | @sec:ckt-parts-as-models |
| $I_\mathrm{s}$ | dòng điện của một nguồn dòng lí tưởng | @sec:ckt-parts-as-models |
| $G$ | điện dẫn của một điện trở, $1/R$ | @sec:ckt-node-voltages |
| $\mathsf{G}$ | ma trận điện dẫn của một mạng | @sec:ckt-node-voltages |
| $V_\mathrm{oc}$ | điện áp hở mạch của một cặp cực | @sec:ckt-thevenin |
| $I_\mathrm{sc}$ | dòng đoản mạch của một cặp cực | @sec:ckt-thevenin |
| $V_\mathrm{Th}$ | hiệu điện thế của một mạch tương đương Thévenin | @sec:ckt-thevenin |
| $R_\mathrm{Th}$ | điện trở của một mạch tương đương Thévenin | @sec:ckt-thevenin |
| $R_\mathrm{L}$ | điện trở của một tải | @sec:ckt-thevenin |
