---
title: Quan niệm sai
source: content/E1-electricity-and-magnetism/06-current/07-cur-misconceptions.md
source_hash: "f2df29a2"
translator: agent
reviewed_by: ""
---

Sáu quan niệm sai về dòng điện và mạch điện rất phổ biến. Mỗi quan niệm dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:cur-used-up (Bóng đèn tiêu thụ dòng điện)
Dòng điện đi ra khỏi một bóng đèn bằng dòng điện đi vào nó. Với dòng điện không đổi, không có điện tích nào tích tụ ở đâu cả, nên theo @eq:cur-continuity, dòng điện như nhau tại mọi tiết diện của một dây dẫn không phân nhánh, trước bóng đèn và sau bóng đèn (@sec:cur-current). Hai ampe kế, mỗi cái ở một phía của bóng đèn, cho cùng một số chỉ. Thứ mà bóng đèn lấy đi là năng lượng: mỗi culông đi qua nó nhả ra năng lượng $V$, và công suất là $IV$ (@eq:cur-power). Dòng điện là vật mang năng lượng, giống như một dây curoa truyền công suất của động cơ tới một cỗ máy mà không bị tiêu hao.
:::

::: misconception mis:cur-fast-electrons (Các electron chạy rất nhanh quanh mạch)
Trong một dây đồng, các electron trôi với tốc độ chưa tới một milimét mỗi giây (@ex:cur-drift-copper). Bóng đèn sáng ngay lập tức vì dây dẫn chứa đầy electron tự do từ đầu này đến đầu kia, và điện trường đẩy chúng được thiết lập trong toàn mạch với tốc độ gần bằng tốc độ ánh sáng (@fig:cur-speeds). Các electron quả thật chuyển động nhanh, khoảng $\qty{1e6}{m/s}$, nhưng theo các hướng ngẫu nhiên, và chuyển động này không đưa điện tích nào đi dọc theo dây, tính tổng lại (@sec:cur-ohm).
:::

::: misconception mis:cur-battery-charge (Pin tích trữ điện tích và nhả nó ra)
Pin cho năng lượng, không cho điện tích. Với mỗi electron rời cực âm của nó, có một electron đi vào cực dương, nên điện tích tổng của nó vẫn bằng không (@sec:cur-emf). Các phản ứng hóa học của nó sinh công $\mathcal{E}$ lên mỗi đơn vị điện tích đi qua nó. Một viên pin đã hết có số electron bằng một viên pin mới; thứ nó mất đi là các hóa chất cho năng lượng. Con số "mA h" trên một viên pin là điện tích có thể đi qua nó trước khi các phản ứng dừng lại.
:::

::: misconception mis:cur-constant-current (Pin luôn cho cùng một dòng điện)
Pin cho một suất điện động gần như cố định, không cho một dòng điện cố định. Dòng điện phụ thuộc vào tải: $I = \mathcal{E}/(R + r)$ (@eq:cur-loop-current). Cùng một viên pin cho $\qty{0.16}{A}$ qua một điện trở $\qty{10}{Ω}$ và $\qty{0.67}{A}$ qua một điện trở $\qty{2.2}{Ω}$ (@lab:cur-cell-resistance). Khi bạn mắc thêm một bóng đèn song song, pin cho dòng điện lớn hơn; khi bạn mắc thêm nó nối tiếp, pin cho dòng điện nhỏ hơn (@sec:cur-circuits).
:::

::: misconception mis:cur-terminal-emf (Hiệu điện thế của pin luôn bằng suất điện động của nó)
Hiệu điện thế giữa hai cực chỉ bằng suất điện động khi không có dòng điện. Khi có dòng điện, nó bằng $\mathcal{E} - Ir$ (@eq:cur-terminal trong @sec:cur-emf). Một viên pin cũ chỉ gần $\qty{1.5}{V}$ trên một vôn kế, vốn hầu như không lấy dòng điện, nhưng điện trở trong của nó lớn, nên khi thắp một bóng đèn, hiệu điện thế của nó giảm còn một nửa hoặc thấp hơn (@ex:cur-battery-load). Một ắc quy ô tô chỉ $\qty{12.6}{V}$ giảm xuống khoảng $\qty{10}{V}$ trong lúc nó quay động cơ khởi động.
:::

::: misconception mis:cur-no-current-capacitor (Không có dòng điện trong một mạch có tụ điện)
Không có điện tích nào đi qua lớp cách điện của tụ điện, nhưng có một dòng điện chạy trong phần còn lại của mạch trong lúc điện tích trên các bản thay đổi. Lúc bắt đầu nạp, dòng điện là $\mathcal{E}/R$, lớn bằng khi có một sợi dây thay cho tụ điện (@eq:cur-rc-charge trong @sec:cur-rc). Dòng điện chỉ dừng khi tụ điện có toàn bộ hiệu điện thế, sau vài hằng số thời gian. Với một sóng vuông hoặc hiệu điện thế xoay chiều của điện lưới, các bản được nạp và phóng điện hết lần này đến lần khác, và dòng điện chạy suốt thời gian đó (@fig:cur-rc-square).
:::
