---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/06-propagation/08-prp-misconceptions.md
source_hash: "50a7b703"
translator: agent
reviewed_by: ""
---

Định luật lan truyền chỉ là một dòng đại số, nhưng các điều kiện của nó rất dễ bị quên. Sáu ý sai về nó hay gặp trong báo cáo thực hành, và mỗi ý được nêu ở đây cùng bằng chứng bác bỏ nó.

::: misconception mis:prp-add-relative (Các độ bất định tương đối của một tích cộng lại)
Với các đầu vào độc lập, bình phương của các độ bất định tương đối cộng lại, mỗi bình phương nhân với bình phương số mũ của nó (@eq:prp-power, @sec:prp-products). Với con lắc, $0{,}250 + 0{,}223 = 0{,}473$ phần trăm phóng đại $u_\mathrm{r}(g) = 0{,}335$ phần trăm thêm 41 phần trăm. Tổng thông thường là một cận của sai số tương đối nếu không sai số nào vượt quá độ bất định của nó. Nó không phải là một độ bất định chuẩn.
:::

::: misconception mis:prp-square (Một bình phương có độ bất định tương đối của căn của nó)
Bình phương làm một độ bất định tương đối tăng gấp đôi, vì số mũ đi vào @eq:prp-power dưới dạng một thừa số. Một viên gạch có cạnh biết tới 1 phần 600 có diện tích biết tới 2 phần 600 (@ex:prp-tile). Chu kì của một con lắc, biết tới 0,11 phần trăm, cho 0,22 phần trăm vào $g$ (@sec:prp-products). Đó là câu trả lời cho câu hỏi thứ nhất của phần Dự đoán: 2 phần trăm.
:::

::: misconception mis:prp-small-inputs (Độ bất định nhỏ ở mọi đầu vào cho một độ bất định nhỏ ở đầu ra)
Đầu ra thừa hưởng mỗi độ bất định nhân với hệ số độ nhạy của nó, và một hệ số có thể lớn. Một góc biết tới nửa độ cho một chiều cao biết tới 1,8 phần trăm ở 40 độ nhưng chỉ tới 10 phần trăm ở 85 độ (@ex:prp-tree, @ex:prp-tower). Một thời gian ngắn biết tới 0,01 s cho một tốc độ biết tới 20 phần trăm (@sec:prp-nonlinear). Hãy nhìn vào $c_i u(x_i)$, không phải vào $u(x_i)$.
:::

::: misconception mis:prp-exact (Định luật lan truyền là chính xác)
Định luật chỉ giữ số hạng bậc một của một khai triển Taylor (@eq:prp-taylor, @sec:prp-law). Nó chính xác với một mô hình tuyến tính theo các đầu vào, và gần đúng với một mô hình gần thẳng trên các độ bất định. Với tòa tháp ở 85 độ, nó thấp hơn 4 phần trăm, và các bước $\pm u$ khác nhau 20 phần trăm (@ex:prp-tower). Hãy kiểm tra nó bằng cách thay đổi mỗi đầu vào theo cả hai chiều.
:::

::: misconception mis:prp-angle (Góc mà bạn ngắm một cái cây không quan trọng)
Góc đóng góp $2u(\theta)/\sin 2\theta$ vào $u_\mathrm{r}(H)$, nhỏ nhất ở 45 độ và tăng nhanh về phía 0 và 90 độ (@eq:prp-best-angle, @sec:prp-design). Nó lớn gấp ba lần ở 10 hay 80 độ. Đó là câu trả lời cho câu hỏi thứ hai của phần Dự đoán: hãy đứng ở nơi góc gần 45 độ, ở một khoảng cách gần bằng chiều cao. Bài thực hành ở ba khoảng cách cho thấy điều đó (@sec:prp-height-lab).
:::

::: misconception mis:prp-step (Một bước bằng một độ bất định luôn cho cùng kết quả với đạo hàm)
Bước $f(x + u) - f(x)$ và tích $f'(x) u$ chỉ khớp nhau ở nơi đường cong gần thẳng trên toàn bộ dải. Ở 85 độ, bước lên là 6,38 m và bước xuống 5,22 m, so với 5,74 m từ đạo hàm (@sec:prp-nonlinear). Ở nơi độ dốc bằng không, như $\sin\theta$ ở 90 độ, đạo hàm cho giá trị không còn bước thì không. Chênh lệch giữa chúng chính là phép kiểm tra, không phải một sai số cần che giấu.
:::
