---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/12-first-order/notes.md
source_hash: "83497cdf"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Isaac Newton công bố quy tắc làm nguội của mình năm 1701, trong một bài báo ngắn bằng tiếng Latin của Philosophical Transactions không ghi tên tác giả [@newton1701]. Ông muốn có một thang nhiệt độ vượt ra ngoài phạm vi của các nhiệt kế thời đó, lên tới nhiệt độ của than đang cháy đỏ. Newton nung nóng một miếng sắt, đặt nó trong một luồng gió đều, và đo thời gian để nó nguội xuống qua điểm nóng chảy của vài kim loại và hợp kim. Ông giả thiết rằng miếng sắt mất nhiệt tỉ lệ với phần vượt so với không khí. Khi đó, sau những khoảng thời gian bằng nhau, phần vượt giảm theo cùng một tỉ số, và ông có thể đọc các nhiệt độ cao từ đồng hồ.

Leonhard Euler đưa ra phương pháp các bước nhỏ vào năm 1768, trong tập đầu của bộ sách về phép tính tích phân [@euler1768], ở chương về cách tích phân gần đúng các phương trình vi phân. Trên mỗi khoảng ngắn, ông giữ tốc độ bằng giá trị ở đầu khoảng, rồi nối các bước lại với nhau.
:::

## Đi tiếp về đâu

Bạn sẽ gặp lại các phương trình của chương này trong những bài toán lớn hơn. Chương 13 giải các phương trình cấp hai: lò xo có tắt dần và mạch RLC. Nghiệm của chúng cũng tách thành trạng thái ổn định và phần quá độ, và hàm mũ vẫn là hàm mũ ấy, nhưng với một tốc độ phức. Nhiều phương trình tuyến tính liên kết với nhau có thể được tách rời nhờ các vectơ riêng, như Chương 11 đã làm với các vật liên kết.

Trong các tập khác, lí thuyết dòng nhiệt của T1 Vật lí nhiệt bắt đầu từ định luật làm nguội. Các mạch điện của E1 Điện học và từ học bắt đầu từ mạch RC, còn vật lí hạt nhân của H1 Vật lí hạt nhân và hạt cơ bản bắt đầu từ định luật phân rã. F5 Vật lí tính toán bàn về các phương pháp giải bằng máy tính, sai số làm tròn và các phương trình cứng của @exr:fod-stable.

## Dữ liệu

Khí quyển Chuẩn Hoa Kỳ năm 1976 [@ussa1976] coi nhiệt độ của không khí là một đường gấp khúc theo độ cao, tới \qty{86}{km}. Áp suất và khối lượng riêng được suy ra từ trọng lượng của không khí phía trên. Bộ dữ liệu `ussa1976` chứa các giá trị cách nhau một kilômét, được tính từ các hằng số định nghĩa của khí quyển chuẩn và được đối chiếu với các bảng in. @ex:fod-half-pressure và @exr:fod-troposphere dùng nó.

## Các sách khác

Boas [@boas2006, Chapter 8] giải các phương trình cấp một tách biến và tuyến tính, với nhiều bài tập vật lí. Riley, Hobson và Bence [@riley2006, Chapter 14] trình bày các phương trình cấp một kĩ hơn, và [@riley2006, Chapter 27] trình bày các phương pháp số để giải chúng. Krane [@krane1988, Chapter 6] trình bày sự phân rã phóng xạ, với các chuỗi phân rã cần đến phương trình tuyến tính có nguồn.
