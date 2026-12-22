---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/07-correlation/08-cov-misconceptions.md
source_hash: "77dc565f"
translator: agent
reviewed_by: ""
---

Tương quan là chỗ dễ hiểu sai, và các báo cáo thực hành cho thấy điều đó. Dưới đây là sáu ý sai hay gặp, mỗi ý kèm bằng chứng bác bỏ nó.

::: misconception mis:cov-rare (Các đầu vào tương quan là hiếm)
Chúng rất phổ biến. Bất kì dụng cụ, hiệu chuẩn, chuẩn tham chiếu hay điều kiện nào phục vụ cho hai đầu vào đều làm chúng tương quan (@sec:cov-shared-error). Một thước dây đo hai chiều dài, một cái cân cân hai khối lượng, một thước cặp đo hai kích thước của đồng xu: trong phòng thí nghiệm, đó là chuyện thường ngày. Ngay cả các hằng số cơ bản cũng tương quan ở hầu hết mọi cặp (@sec:cov-codata). Vậy với mỗi cặp đầu vào, hãy hỏi: chúng có chung điều gì?
:::

::: misconception mis:cov-worse (Một tương quan luôn làm kết quả kém chắc chắn hơn)
Một tương quan dương có hại trong một tổng hay một tích, và có ích trong một hiệu hay một tỉ số (@sec:cov-law, @sec:cov-ratio). Lấy hai chiều dài đo trên cùng một thước dây. Hiệu của chúng được biết tốt hơn 2,7 lần so với khi hai chiều dài độc lập (@ex:cov-tape). Tỉ số hai khối lượng trên cùng một cái cân còn tốt hơn 26 lần (@ex:cov-ratio). Đây là lời giải cho phần Dự đoán. Hiệu được biết tốt hơn, và tỉ số được biết đến khoảng 0,03 phần trăm. Vậy tương quan có hại hay không là do mô hình, không do bản thân tương quan.
:::

::: misconception mis:cov-zero (Một hệ số tương quan gần không nghĩa là hai đại lượng không phụ thuộc vào nhau)
Hệ số tương quan chỉ đo đường thẳng bám theo đám điểm tốt đến đâu. Một đường cong có thể lọt qua nó. Cho $\delta_1$ là một sai số có phân bố đối xứng và $\delta_2 = \delta_1^2$. Sai số thứ hai phụ thuộc hoàn toàn vào sai số thứ nhất, nhưng hiệp phương sai của chúng là trung bình của $\delta_1^3$, bằng không (@fig:cov-r-zero). Các sai số độc lập có $r = 0$; điều ngược lại không đúng (@sec:cov-covariance). Điều này có làm hỏng định luật lan truyền không? Không, vì định luật ấy tuyến tính gần các ước lượng, và với định luật tuyến tính thì $r$ là con số đúng. Với mô hình cong trong phạm vi các độ bất định thì có thể không còn đúng (@sec:prp-nonlinear).
:::

::: figure fig:cov-r-zero {fig=f2-07-r-zero width=0.8}
Phụ thuộc mà không tương quan, từ 400 sai số mô phỏng. Mỗi điểm có $\delta_1$ lấy từ một phân bố chuẩn có độ lệch chuẩn 1 và $\delta_2 = \delta_1^2$. Các điểm nằm trên một parabol đi qua gốc tọa độ, và hệ số tương quan của đám điểm gần bằng 0. Đường thẳng khớp nhất qua đám điểm, nét đứt, nằm ngang.
:::

::: misconception mis:cov-same-type (Số đọc từ hai dụng cụ cùng loại thì tương quan)
Một sai số chung cần một nguyên nhân chung, không phải một nhà sản xuất chung. Hai cân nhà bếp cùng một mẫu, mỗi cân có sai số hiệu chuẩn riêng, cho các khối lượng độc lập. Hình mở đầu cũng cho thấy như vậy. Mỗi thước dây mô phỏng có độ giãn riêng, nên 400 thước dây là 400 lần rút độc lập (@sec:cov-shared-error). Tương quan nằm giữa hai chiều dài đọc bằng cùng một thước. Giờ hãy hiệu chuẩn cả hai cân theo cùng một chuẩn tham chiếu. Chuẩn đó là nguyên nhân chung, và hai khối lượng trở nên tương quan.
:::

::: misconception mis:cov-two-independent (Một sai số chung có thể được coi như hai sai số độc lập)
Người ta dễ ghi sai số chung vào bảng tổng hợp của từng đầu vào, như thể mỗi đầu vào có lần rút riêng. Nhưng khi đó hai bản sao mất đi dấu chung. Trong tỉ số, sai số không triệt tiêu, còn trong tổng, nó không nhân đôi. Với hai khối lượng trên một cái cân, cách này cho 0,82 phần trăm thay vì 0,031 phần trăm (@ex:cov-ratio). Với tổng của hai chiều dài trên một thước dây, nó cho 1,72 mm thay vì 2,35 mm (@ex:cov-tape). Hoặc mang theo hiệp phương sai (@eq:cov-shared và @sec:cov-law), hoặc biến sai số chung thành một đầu vào riêng.
:::

::: misconception mis:cov-cause (Một tương quan mạnh nghĩa là cái này gây ra cái kia)
Hai nhiệt kế của @ex:cov-thermometers có $r = 0{,}99$. A có đẩy B không? Không. Không cái nào làm cái kia thay đổi; cả hai đều theo bể. Tương quan giữa hai ước lượng đến từ nguyên nhân chung, như dụng cụ chung hay điều kiện chung. Nó không nói gì về chiều của quan hệ nhân quả (@sec:cov-covariance). Điều tương tự đúng với dữ liệu nói chung. Hai đại lượng cùng tăng theo thời gian thì tương quan, dù có quan hệ nhân quả hay không.
:::
