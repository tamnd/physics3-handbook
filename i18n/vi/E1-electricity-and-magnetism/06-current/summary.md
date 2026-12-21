---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/06-current/summary.md
source_hash: "e787aa7d"
translator: agent
reviewed_by: ""
---

- Cường độ dòng điện qua một mặt là điện tích đi qua mặt đó trong một đơn vị thời gian, $I = \mathrm{d}q/\mathrm{d}t$. Đơn vị của nó là ampe, $\qty{1}{A} = \qty{1}{C/s}$. Mật độ dòng điện $\mathbf{J}$ là cường độ dòng điện trên một đơn vị diện tích, và cường độ dòng điện qua một mặt là thông lượng của $\mathbf{J}$ qua mặt đó.
- Nếu các hạt tải điện có điện tích $q$, với $n$ hạt trong mỗi mét khối, trôi với tốc độ $v_\mathrm{d}$, thì $J = nqv_\mathrm{d}$ và $I = nqAv_\mathrm{d}$. Trong một dây đồng tiết diện $\qty{1}{mm^2}$ có dòng điện $\qty{1}{A}$, các electron trôi với tốc độ khoảng $\qty{0.07}{mm/s}$. Bóng đèn sáng ngay vì điện trường, do các điện tích trên bề mặt dây dẫn tạo ra, lan tới mọi phần của mạch với tốc độ gần bằng tốc độ ánh sáng.
- Điện tích được bảo toàn, nên dòng điện đi ra khỏi một mặt kín bằng tốc độ giảm của điện tích bên trong. Trong một dòng điện không đổi, dòng điện đi vào một mặt kín bất kì lại đi ra khỏi mặt đó.
- Điện trở của một vật là $R = V/I$, tính bằng ôm. Định luật Ohm nói rằng $R$ không đổi với một kim loại ở nhiệt độ không đổi. Đó là một tính chất của một số vật liệu, không phải là một định luật của tự nhiên: bóng đèn sợi đốt và điốt không tuân theo nó.
- Ở dạng cục bộ, $\mathbf{J} = \sigma\mathbf{E}$, với độ dẫn điện $\sigma$ và điện trở suất $\rho = 1/\sigma$. Một dây dẫn đồng chất có $R = \rho L/A$. Đồng có $\rho = \qty{1.68e-8}{Ω m}$ ở $\qty{20}{°C}$.
- Trong mô hình Drude, các electron được điện trường tăng tốc và mất vận tốc trôi trong các va chạm, trung bình cứ sau mỗi khoảng thời gian $\tau$. Điều này cho $\sigma = ne^2\tau/m$, với $\tau \approx \qty{2.5e-14}{s}$ đối với đồng. Mô hình giải thích được định luật Ohm, nhưng cho sai sự thay đổi theo nhiệt độ và cho quãng đường tự do quá ngắn. Vật lí lượng tử sửa cả hai điều đó.
- Điện trở suất của một kim loại tăng khoảng 0,4 phần trăm cho mỗi kelvin ở gần nhiệt độ phòng. Ở nhiệt độ thấp, nó giảm tới một giá trị dư do các tạp chất quyết định. Thuỷ ngân và nhiều kim loại khác mất hoàn toàn điện trở dưới một nhiệt độ tới hạn: chúng trở thành chất siêu dẫn.
- Một nguồn có suất điện động $\mathcal{E}$ thực hiện công $\mathcal{E}$ lên mỗi đơn vị điện tích mà nó dịch chuyển qua bên trong nó, bằng một lực không phải là lực điện. Một nguồn thật là một suất điện động mắc nối tiếp với một điện trở trong $r$. Với một tải $R$, $I = \mathcal{E}/(R + r)$, và hiệu điện thế giữa hai cực là $V = \mathcal{E} - Ir$.
- Một dòng điện $I$ đi qua một độ giảm điện thế $V$ cho công suất $P = IV$. Trong một điện trở, công suất này bằng $I^2R = V^2/R$, và toàn bộ biến thành nhiệt. Một nguồn cho công suất lớn nhất khi tải có $R = r$, nhưng khi đó nó lãng phí một nửa; các hệ thống điện thật làm việc với $R \gg r$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I$ | cường độ dòng điện | @sec:cur-current |
| $\mathbf{J}$ | mật độ dòng điện | @sec:cur-current |
| $n$ | số hạt tải điện trong một đơn vị thể tích | @sec:cur-current |
| $q$ | điện tích của một hạt tải điện | @sec:cur-current |
| $\mathbf{v}_\mathrm{d}$ | vận tốc trôi của các hạt tải điện | @sec:cur-current |
| $A$ | diện tích của một tiết diện | @sec:cur-current |
| $R$ | điện trở của một vật hay của một tải | @sec:cur-ohm |
| $\sigma$ | độ dẫn điện | @sec:cur-ohm |
| $\rho$ | điện trở suất | @sec:cur-ohm |
| $L$ | chiều dài của một dây dẫn | @sec:cur-ohm |
| $\tau$ | thời gian trung bình giữa hai va chạm | @sec:cur-ohm |
| $\ell$ | quãng đường tự do trung bình | @sec:cur-ohm |
| $\alpha$ | hệ số nhiệt của điện trở suất | @sec:cur-ohm |
| $T$ | nhiệt độ | @sec:cur-ohm |
| $\mathcal{E}$ | suất điện động của một nguồn | @sec:cur-emf |
| $r$ | điện trở trong của một nguồn | @sec:cur-emf |
| $V$ | hiệu điện thế, hay hiệu điện thế giữa hai cực của một nguồn | @sec:cur-emf |
| $P$ | công suất | @sec:cur-emf |
| $\eta$ | hiệu suất | @sec:cur-emf |
