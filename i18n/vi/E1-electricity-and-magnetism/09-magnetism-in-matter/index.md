---
title: Từ tính của vật chất
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/index.md
source_hash: "b4f88587"
translator: agent:e1ch03
reviewed_by: ""
---

::: figure fig:mmt-opening {fig=e1-09-opening width=1}
(a) Một ống hút được cân bằng trên một đầu ghim, mỗi đầu gắn một quả nho, nhìn từ trên xuống. Một chồng bốn nam châm đĩa được đưa lại gần một quả nho, và quả nho dịch ra xa nó; đường viền nét đứt chỉ vị trí của ống hút sau khi quay. (b) Cũng chồng nam châm đó nhấc một cây đinh sắt. Hình vẽ theo đúng tỉ lệ.
:::

Đưa một nam châm mạnh lại gần một cây đinh sắt, cây đinh nhảy tới nó. Đưa nó lại gần một đồng xu bằng đồng, dường như không có gì xảy ra. Bây giờ hãy cân bằng một ống hút trên một đầu ghim, gắn một quả nho vào mỗi đầu, và đưa nam châm lại gần một quả nho. Quả nho từ từ dịch ra xa, như @fig:mmt-opening cho thấy. Quả nho phần lớn là nước, và nam châm đẩy nước ra xa. Nam châm không chỉ hút sắt: nó tác dụng lên mọi vật chất, nhưng với hầu hết vật chất, tác dụng ấy yếu đến mức phải có một cái cân thật nhạy và đứng yên mới thấy được.

Vậy vì sao nam châm hút được sắt mà không hút đồng, và vì sao một quả nho dịch ra xa một nam châm mạnh? Câu trả lời nằm ở các nguyên tử. Các electron của nguyên tử chuyển động, và điện tích chuyển động là một dòng điện. Chương 7 và Chương 8 đã chỉ ra rằng dòng điện tạo ra từ trường và từ trường tác dụng lên dòng điện. Vậy một nguyên tử có thể là một vòng dòng điện rất nhỏ, tức một nam châm nhỏ, và một mẩu vật chất chứa khoảng $10^{23}$ nguyên tử. Nam châm tác dụng lên vật chất thế nào là tùy vào cách các nguyên tử phản ứng với từ trường của nó. Trong nước, chúng không có mômen riêng, và từ trường tạo ra cho chúng một mômen nhỏ ngược hướng với nó. Trong nhôm, từ trường làm các nam châm nhỏ quay theo nó một chút. Trong sắt, chúng xếp thẳng hàng theo từ trường và theo nhau.

Chương này đi từ các nguyên tử lên đến khối vật chất. Nó định nghĩa độ từ hóa $\mathbf{M}$, tức mômen từ trên một đơn vị thể tích, chỉ ra rằng một vật bị từ hóa tác dụng đúng như một tập hợp dòng điện trên bề mặt của nó, và đưa vào trường $\mathbf{H}$, chỉ phụ thuộc vào các dòng điện mà ta điều khiển được. Sau đó nó chia vật chất thành ba loại theo cách phản ứng: nghịch từ, thuận từ và sắt từ.

## Mục tiêu

Sau chương này bạn có thể:

- mô hình hóa một nguyên tử như một vòng dòng điện có mômen từ, liên hệ mômen với mômen động lượng, và nói mô hình cổ điển này sai ở đâu;
- tính từ trường của một lưỡng cực từ và nói nó giảm nhanh thế nào theo khoảng cách;
- định nghĩa $\mathbf{M}$, dòng điện liên kết, $\mathbf{H}$, $\chi_m$ và $\mu_r$, và tính các trường trong một thanh vật chất dài đặt trong một ống dây;
- phân biệt tính nghịch từ, thuận từ và sắt từ theo dấu và độ lớn của $\chi_m$ và theo ảnh hưởng của nhiệt độ;
- ước lượng lực của một nam châm lên một quả nho, và từ trường nâng được một con ếch;
- đọc một chu trình từ trễ: cảm ứng từ dư, lực kháng từ và năng lượng mất đi trong mỗi chu trình;
- đo mômen của một nam châm đĩa bằng điện thoại từ sự giảm theo $1/r^3$ của từ trường của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng từ trường của dòng điện, lực và mômen lực của từ trường lên một vòng dòng điện, và định luật Ampère, từ Chương 7 và Chương 8. Nó cũng dùng điện trường của một lưỡng cực điện từ Chương 2. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:mmt-ready
1. Một vòng dây tròn bán kính $\qty{2.0}{cm}$ mang dòng điện $\qty{3.0}{A}$. Mômen từ của nó bằng bao nhiêu, và hướng theo chiều nào? (Chương 7)
2. Một ống dây dài có 800 vòng trên chiều dài $\qty{0.40}{m}$ và mang dòng $\qty{0.50}{A}$. Từ trường bên trong nó bằng bao nhiêu? (@sec:bsv-ampere)
3. Từ trường trên trục của một vòng dây tròn bán kính $a$ mang dòng $I$, tại khoảng cách $z$ tính từ tâm của nó, bằng bao nhiêu? (@sec:bsv-biot-savart)
4. Một mômen từ $\mathbf{m}$ nằm trong một từ trường đều $\mathbf{B}$. Năng lượng của nó bằng bao nhiêu, và từ trường làm nó quay theo chiều nào? (Chương 7)
5. Ở xa một lưỡng cực điện, độ lớn điện trường của nó thay đổi thế nào khi khoảng cách tăng gấp đôi? (Chương 2)
:::

## Dự đoán

@fig:mmt-predict cho thấy năm vật nhỏ treo trên các sợi chỉ phía trên cực bắc của một nam châm mạnh: một cái kẹp giấy bằng sắt, một đồng xu bằng đồng, một viên giấy nhôm vo tròn, một quả nho và một chiếc nhẫn vàng.

::: figure fig:mmt-predict {fig=e1-09-predict}
Năm vật treo trên các sợi chỉ phía trên cực bắc của một nam châm mạnh: một cái kẹp giấy bằng sắt, một đồng xu bằng đồng, một viên giấy nhôm vo tròn, một quả nho và một chiếc nhẫn vàng.
:::

Trước khi đọc tiếp, hãy viết ra cho từng vật: nam châm hút nó, đẩy nó, hay không làm gì? Vật nào trong năm vật chuyển động nhiều nhất? Câu trả lời của bạn có thay đổi với cực nam không? @sec:mmt-dia-para trả lời các câu hỏi cho bốn trường hợp yếu, và mục về tính sắt từ trong phần thứ hai của chương trả lời chúng cho sắt.
