---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/13-variations/08-var-misconceptions.md
source_hash: "26fdc0dc"
translator: agent
reviewed_by: ""
---

Khi đáp số là cả một đường cong, ta dễ đoán theo cảm nhận hằng ngày, và nhiều phỏng đoán như thế sai. Dưới đây là sáu quan niệm sai thường gặp. Mỗi điều đi kèm mục hoặc bài thí nghiệm trả lời nó.

::: misconception mis:var-shortest-fastest (Máng ngắn nhất là máng nhanh nhất)
Máng thẳng là đường ngắn nhất từ điểm xuất phát đến điểm cuối. Vậy mà hạt mất \qty{1.01}{s} trên máng thẳng, còn trên đường cycloid dài hơn \qty{9}{\%} chỉ mất \qty{0.806}{s} (@sec:var-brachistochrone). Thời gian phụ thuộc vào cả độ dài lẫn tốc độ dọc đường, và máng đổ dốc sớm cho hạt tốc độ sớm. Chỉ khi tốc độ như nhau ở mọi nơi, như ánh sáng trong một môi trường, đường ngắn nhất mới đồng thời là đường nhanh nhất.
:::

::: misconception mis:var-el-minimum (Phương trình Euler-Lagrange tìm ra cực tiểu)
Phương trình chỉ nói rằng biến phân bậc nhất bằng không, nên nó tìm ra cực tiểu, cực đại và yên ngựa như nhau (@sec:var-euler-lagrange). Biến phân bậc hai quyết định đó là loại nào. Đường tròn lớn đi vòng phía xa trên quả địa cầu thỏa mãn phương trình nhưng không phải đường ngắn nhất. Con lắc dao động lâu hơn nửa chu kì tuân theo @eq:var-pendulum trên một đường đi có tác dụng là yên ngựa (@sec:var-action).
:::

::: misconception mis:var-chain-parabola (Sợi xích treo có dạng parabol)
Sợi xích dài \qty{2.0}{m} treo giữa hai cái đinh cách nhau \qty{1.5}{m} có dạng đường dây xích $a\cosh(x/a)$. Nó võng \qty{0.589}{m} và nghiêng $61{,}0^\circ$ tại hai cái đinh. Parabol cùng chiều dài võng \qty{0.600}{m} và rời hai cái đinh dưới góc $58{,}0^\circ$ (@sec:var-constraints). Ở phần đáy, hai đường gần như trùng nhau, nên Galileo đã nhầm. Parabol là hình dạng của dây cáp đỡ một tải trải đều theo phương ngang, như dây cáp đỡ mặt cầu treo.
:::

::: misconception mis:var-light-chooses (Ánh sáng chọn đường đi, như thể nó biết trước điểm cuối)
Nguyên lí Fermat so sánh những đường đi trọn vẹn, nhưng ánh sáng không thử từng đường. Tại mỗi điểm, ánh sáng theo các quy luật sóng tại chỗ, và đường đi tạo thành làm thời gian dừng (@sec:var-fermat). Tia sáng từ ngọn đèn tới viên sỏi vẫn đổi hướng ở mặt phân cách y như vậy nếu không có viên sỏi ở đó. Thời gian dừng thậm chí có thể là thời gian dài nhất so với các đường lân cận, như với tia sáng bên trong gương tròn (@exr:var-round-mirror).
:::

::: misconception mis:var-steepest (Đường cycloid nhanh nhất vì nó là máng dốc nhất)
Máng rơi thẳng rồi chạy ngang dốc hơn đường cycloid suốt đoạn đi xuống, vậy mà vẫn thua: \qty{0.903}{s} so với \qty{0.806}{s} (@sec:var-brachistochrone). Khởi đầu dốc cho hạt tốc độ, nhưng máng cứ dốc mãi thì hạt không tiến được theo phương ngang. Đường cycloid chia độ cao tụt xuống cho cả hai việc ấy trên suốt quãng đường. Phương trình Euler-Lagrange tìm ra cách chia tốt nhất tại mỗi điểm.
:::

::: misconception mis:var-rolling-sliding (Viên bi lăn có cùng thời gian với hạt trượt)
Ở cùng một tốc độ, viên bi lăn không trượt có động năng bằng $\tfrac75$ động năng khi trượt. Vì thế trên mọi máng nó chậm hơn $\sqrt{7/5} = 1{,}18$ lần: \qty{0.603}{s} thay cho \qty{0.509}{s} trên đường cycloid của bài thí nghiệm (@sec:var-race-lab). Thứ tự các máng và tỉ số thời gian giữa chúng giữ nguyên, vì hệ số này như nhau trên mọi máng.
:::
