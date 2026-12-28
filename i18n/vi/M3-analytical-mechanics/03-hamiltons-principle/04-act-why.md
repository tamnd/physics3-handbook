---
title: Vì sao lại là một nguyên lí về đường đi
source: content/M3-analytical-mechanics/03-hamiltons-principle/04-act-why.md
source_hash: "39f28b47"
translator: agent:m1ch12
reviewed_by: ""
---

Định luật II Newton có tính cục bộ theo thời gian: lực lúc này quyết định gia tốc lúc này. Nguyên lí Hamilton so sánh cả những đường đi trọn vẹn, với hai đầu được cố định từ trước. Hai cách cho cùng một chuyển động, như @sec:act-principle đã cho thấy. Nhưng vì sao các định luật chuyển động lại có một dạng đánh giá cả những đường đi trọn vẹn? Mục này đưa ra hai câu trả lời. Ánh sáng tuân theo một quy tắc cùng dạng, và cơ học lượng tử giải thích cả hai.

## Ánh sáng làm mẫu

E3 đã thấy rằng ánh sáng đi từ một điểm đến một điểm khác theo một đường đi có thời gian dừng (@def:rfr-least-time). Với ánh sáng đi từ không khí vào nước, thời gian của một đường gấp khúc phụ thuộc vào chỗ nó gặp mặt nước. Độ dốc của nó bằng không ở nơi định luật Snell được thỏa mãn (@eq:rfr-stationary). Cấu trúc này là cấu trúc của nguyên lí Hamilton. Mỗi đường đi nhận một con số, hai đầu cố định, và đường đi thật làm con số đó dừng (@fig:act-fermat).

::: figure fig:act-fermat {fig=m3-03-fermat width=1}
Hai nguyên lí cùng dạng. (a) Ánh sáng từ một điểm trong không khí đến một điểm trong nước. Trong các đường gấp khúc qua mặt nước (xám), tia thật (đậm) đi mất một thời gian dừng. (b) Một quả bóng từ một bàn tay đến một bàn tay khác trong một thời gian cố định. Trong các đường đi có cùng hai đầu (xám), đường thật (đậm) có tác dụng dừng.
:::

Sự giống nhau này không phải là một tình cờ của lịch sử. Hamilton nghiên cứu quang học tia trước khi chuyển sang cơ học, và các bài báo năm 1834 và 1835 của ông đã mang phương pháp ấy sang [@hamilton1834; @hamilton1835]. Ánh sáng cũng cho thấy "tối thiểu" là một từ sai. Một tia phản xạ bên trong một gương cong có thể đi theo đường có thời gian dài nhất so với các đường lân cận. Nguyên lí Fermat, cũng như nguyên lí Hamilton, là một nguyên lí về một con số dừng.

Với ánh sáng thì lí do đã được biết: ánh sáng là một sóng. Mỗi đường đi mang một sóng có pha tăng theo thời gian nó đi mất. Các đường đi gần đường dừng đều đi mất gần như cùng một thời gian, nên các sóng của chúng đến cùng pha và cộng lại. Các đường đi xa nó có thời gian thay đổi nhanh từ đường này sang đường khác, nên các sóng của chúng đến lệch pha và triệt tiêu nhau. Tia sáng là dải hẹp các đường đi có sóng ăn khớp với nhau.

## Tổng theo các đường đi

Năm 1948 Feynman đã chỉ ra rằng cơ học lượng tử vận hành theo cùng cách đó với một hạt [@feynman1948]. Mỗi đường đi từ điểm đầu đến điểm cuối nhận một mũi tên nhỏ có độ dài cố định. Mũi tên quay trọn một vòng mỗi khi tác dụng của đường đi tăng thêm một hằng số Planck $h = 2\pi\hbar$. Các mũi tên của mọi đường đi được cộng nối đuôi nhau, và bình phương độ dài của tổng ấy cho xác suất của chuyến đi.

Gần đường đi dừng tác dụng chỉ đổi ở bậc hai, nên các mũi tên của những đường đi lân cận chỉ cùng một hướng và cộng lại. Xa nó tác dụng đổi nhanh, các mũi tên chỉ mọi hướng, và chúng triệt tiêu nhau. Những mũi tên còn lại thuộc về các đường đi có tác dụng cách giá trị dừng trong vòng vài $\hbar$ (@fig:act-arrows). Đường đi cổ điển là nơi dải này nằm.

::: figure fig:act-arrows {fig=m3-03-arrows width=1}
Tổng theo các đường đi với các độ uốn hình sin của một cú ném. (a) Mũi tên của mỗi đường đi bị uốn quay một góc $\Delta S/\hbar$, tăng theo $\varepsilon^2$. (b) Các mũi tên của những đường đi từ $\varepsilon = -3\,\varepsilon_\hbar$ đến $3\,\varepsilon_\hbar$, nối đuôi nhau. Các mũi tên của những đường đi gần $\varepsilon = 0$ chỉ cùng một hướng và tạo thành phần giữa dài và thẳng của chuỗi. Những mũi tên ở xa cuộn lại thành hai đầu và góp thêm rất ít.
:::

Đây là lí do của nguyên lí Hamilton, được trình bày ở đây bằng lời. Bản thân cơ học lượng tử bắt đầu ở Q1, và tổng theo các đường đi thuộc về các tập sau. Điều quan trọng với cơ học là độ lớn của $\hbar$.

## Độ lớn của lượng tử tác dụng

Hằng số Planck rút gọn là $\hbar = \const{hbar}$, cùng đơn vị với tác dụng. Một đường đi có thể lệch khỏi đường cổ điển bao xa trước khi tác dụng của nó đổi một lượng $\hbar$? Với độ uốn hình sin của @ex:act-sine-bend, @eq:act-sine-bend cho $\pi^2 m\varepsilon^2/(4T) = \hbar$, nên

$$ \varepsilon_\hbar = \sqrt{\frac{4\hbar T}{\pi^2 m}} . $$ {#eq:act-eps-hbar}

Các đường đi bị uốn nhiều hơn hẳn $\varepsilon_\hbar$ triệt tiêu nhau. Các đường đi bị uốn ít hơn cộng lại, và chúng tạo nên độ nhòe của chuyển động quanh đường đi cổ điển.

::: example ex:act-hbar (Một quả bóng và một electron)
*Bài toán.* Tìm $\varepsilon_\hbar$ cho quả bóng của @ex:act-throw, với $m = \qty{0.15}{kg}$ và $T = \qty{1.0}{s}$. Tìm nó cho một electron, khối lượng $m_\mathrm{e} = \const{m_e}$, trong \qty{1.0}{ns}. So sánh mỗi giá trị với kích thước của vật chuyển động.

*Lời giải.* Với quả bóng, @eq:act-eps-hbar cho $\varepsilon_\hbar = \qty{1.7e-17}{m}$, một phần trăm kích thước của một proton. Tác dụng của đường đi thật của nó, \qty{0.599}{J.s}, bằng $5{,}7 \times 10^{33}$ lần $\hbar$. Với electron, $\varepsilon_\hbar = \qty{2.2e-7}{m}$, gấp hai nghìn lần kích thước của một nguyên tử, \qty{1e-10}{m}.

*Kiểm tra.* $\varepsilon_\hbar$ tỉ lệ với $1/\sqrt{m}$, và electron nhẹ hơn quả bóng $1{,}6 \times 10^{29}$ lần. Vậy độ nhòe của nó lớn hơn $4 \times 10^{14}$ lần, trước khi tính đến sự thay đổi của $T$. Thời gian ngắn hơn $10^9$ lần, điều này lấy lại một thừa số $3 \times 10^4$. Gộp lại ta được $1{,}3 \times 10^{10}$, và $\qty{1.7e-17}{m} \times 1{,}3 \times 10^{10} = \qty{2.2e-7}{m}$, như đã tìm.
:::

Vậy một quả bóng có một đường đi sắc nét, và tổng theo các đường đi trả lại nguyên lí Hamilton mà không có độ nhòe nào nhìn thấy được. Một electron trong nguyên tử có tác dụng cỡ vài $\hbar$, và không có một đường đi duy nhất nào. Cơ học là giới hạn trong đó tác dụng rất lớn so với thang đo $\hbar$. Đó là lí do tác dụng, một đại lượng thoạt nhìn có vẻ lạ, lại quan trọng đến thế: nó là con số mà thế giới lượng tử dùng để đếm.

::: check chk:act-why
1. Tìm $\varepsilon_\hbar$ cho một hạt bụi \qty{1.0}{\micro g} trong \qty{1.0}{s}.
2. Mũi tên của cú ném thật trong @ex:act-throw quay được bao nhiêu vòng trọn?
3. Vì sao các mũi tên của những đường đi xa đường đi dừng triệt tiêu nhau, còn những mũi tên gần nó thì cộng lại?
4. Một tia phản xạ bên trong một gương cong theo một đường có thời gian dài nhất so với các đường lân cận. Điều này nói gì về từ "tối thiểu" trong một nguyên lí về đường đi?
:::
