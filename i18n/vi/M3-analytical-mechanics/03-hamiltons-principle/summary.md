---
title: Tóm tắt
source: content/M3-analytical-mechanics/03-hamiltons-principle/summary.md
source_hash: "e824b3c0"
translator: agent:m1ch12
reviewed_by: ""
---

- Một đường đi là một cách chọn bất kì các tọa độ như hàm của thời gian giữa hai thời điểm. Tác dụng của nó là $S = \int\mathcal{L}\,\mathrm{d}t$, một con số cho cả đường đi, tính bằng jun giây.
- Với một quả bóng được ném xa \qty{4.0}{m} trong \qty{1.0}{s}, các đường đi $z_a = a\,\tfrac12 g\,t(T - t)$ có $S(a) = \tfrac12 mv_x^2T + (mg^2T^3/24)(a^2 - 2a)$. Đường đi thật $a = 1$ có tác dụng thấp nhất, \qty{0.599}{J.s} với một quả bóng \qty{0.15}{kg}; đường thẳng có \qty{1.20}{J.s}.
- Tác dụng là diện tích dưới đồ thị của $\mathcal{L}$ theo thời gian. Một cung cao hơn được thêm thế năng và làm giảm $S$, nhưng cần tốc độ lớn hơn và làm tăng nó; đường đi thật cân bằng hai điều này.
- Một độ uốn $\eta$ với hai đầu cố định làm tác dụng của cú ném thật đổi chỉ ở bậc hai. Độ biến thiên là $\pi^2m\varepsilon^2/(4T)$, tức \qty{0.0037}{J.s} với một độ uốn hình sin \qty{0.10}{m}. Một đường đi không có biến thiên bậc nhất là một đường đi có tác dụng dừng.
- Biến phân bậc nhất của mọi tác dụng là $\delta S = \varepsilon\int(\partial\mathcal{L}/\partial q - \frac{\mathrm{d}}{\mathrm{d}t}\partial\mathcal{L}/\partial\dot q)\,\eta\,\mathrm{d}t$. Vì nó phải triệt tiêu với mọi độ uốn, biểu thức trong ngoặc bằng không, và phương trình Lagrange suy ra.
- Nguyên lí Hamilton: trong tất cả các đường đi giữa những chỗ cho trước tại hai thời điểm cho trước, chuyển động theo đường đi có tác dụng dừng. Nó đúng trong mọi tọa độ, vì tác dụng không phụ thuộc vào cách gọi tên các vị trí.
- Một đường đi sai có một độ dốc trong không gian các đường đi. Với cung thấp $a = 0{,}5$, một độ uốn \qty{1.0}{cm} hướng lên làm tác dụng giảm \qty{0.0047}{J.s}.
- Các định luật Newton cần một điểm xuất phát; nguyên lí Hamilton cần hai đầu. Cả hai cho hai số với mỗi tọa độ.
- Biến thiên bậc hai là $\tfrac12\int(m\dot\eta^2 - U''\eta^2)\,\mathrm{d}t$. Với $U'' \le 0$, như với một hạt tự do hay trọng trường đều, mọi đường đi thật là một cực tiểu.
- Với một dao động tử độ uốn $\sin(n\pi t/T)$ làm tác dụng đổi một lượng $\tfrac14 m\varepsilon^2T(n^2\pi^2/T^2 - \omega_0^2)$. Quá nửa chu kì độ uốn $n = 1$ làm giảm nó, và đường đi thật là một điểm yên ngựa, dù vẫn dừng.
- Các đường đi thật từ một điểm xuất phát gặp lại nhau đánh dấu một tiêu điểm động học. Một đường đi thật là cực tiểu nếu nó kết thúc trước tiêu điểm đầu tiên, và là điểm yên ngựa nếu kết thúc sau đó. Dao động tử có tiêu điểm sau nửa chu kì; một quả bóng trong trọng trường đều không có tiêu điểm nào.
- Nguyên lí Fermat cho ánh sáng có cùng dạng, với thời gian thay cho tác dụng. Ánh sáng tuân theo nó vì ánh sáng là một sóng mà các đường đi chỉ cộng cùng pha gần đường đi dừng.
- Trong cơ học lượng tử mỗi đường đi mang một mũi tên quay một vòng với mỗi $h$ của tác dụng. Các đường đi cộng lại nằm trong khoảng $\varepsilon_\hbar = \sqrt{4\hbar T/(\pi^2m)}$ quanh đường cổ điển: \qty{1.7e-17}{m} với quả bóng, \qty{2.2e-7}{m} với một electron trong \qty{1.0}{ns}.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | tác dụng của một đường đi, $\int\mathcal{L}\,\mathrm{d}t$ | @sec:act-action |
| $a$ | độ kéo giãn của các đường đi thử $z_a$ của một cú ném | @sec:act-action |
| $\eta$ | độ uốn của một đường đi, bằng không ở cả hai đầu | @sec:act-action |
| $\varepsilon$ | độ lớn của một độ uốn | @sec:act-action |
| $\delta S$ | biến phân bậc nhất của tác dụng | @sec:act-principle |
| $\Delta S_n$ | độ biến thiên của tác dụng của một dao động tử với độ uốn $\sin(n\pi t/T)$ | @sec:act-minimum |
| $\varepsilon_\hbar$ | độ uốn làm tác dụng đổi một lượng $\hbar$ | @sec:act-why |
