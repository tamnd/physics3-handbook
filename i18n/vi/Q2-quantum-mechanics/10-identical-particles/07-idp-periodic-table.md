---
title: Bảng tuần hoàn
source: content/Q2-quantum-mechanics/10-identical-particles/07-idp-periodic-table.md
source_hash: "43909138"
translator: agent
reviewed_by: ""
---

Năm 1869, Dmitri Mendeleev xếp các nguyên tố theo thứ tự, vì tính chất hoá học của chúng cứ lặp đi lặp lại. Ông để trống những chỗ dành cho các nguyên tố chưa ai thấy, và về sau người ta tìm ra chúng. Nhưng ông không thể nói vì sao cái bảng có các hàng, và vì sao các hàng dài 2, 8, 8, 18, 18 và 32. Bây giờ bạn có thể đọc các độ dài ấy từ thứ tự lấp đầy.

## Một hàng kết thúc ở đâu

Hãy đi dọc theo @eq:idp-filling và tìm những bậc lớn. Từ 1s đến 2s là một bậc lớn, vì electron phải sang lớp tiếp theo. Từ 2s đến 2p là một bậc nhỏ. Từ 2p đến 3s lại là một bậc lớn. Sau đó, cách sắp xếp vẫn như thế: bậc lớn luôn đến sau một mức p, ngay trước mức s tiếp theo. Các trạng thái nằm giữa hai bậc lớn tạo thành một hàng.

| Hàng | Các mức | Số chỗ | Nguyên tố cuối |
| --- | --- | --- | --- |
| 1 | 1s | 2 | heli |
| 2 | 2s 2p | $2 + 6 = 8$ | neon |
| 3 | 3s 3p | $2 + 6 = 8$ | agon |
| 4 | 4s 3d 4p | $2 + 10 + 6 = 18$ | kripton |
| 5 | 5s 4d 5p | $2 + 10 + 6 = 18$ | xenon |
| 6 | 6s 4f 5d 6p | $2 + 14 + 10 + 6 = 32$ | radon |

: Các hàng của bảng các nguyên tố. {#tbl:idp-rows}

Hai con số của cơ học lượng tử đứng sau tất cả những điều này. Một là $2l + 1$ hướng của một mômen động lượng. Hai là số 2 của spin. Nếu electron không có spin, các hàng sẽ có 1, 4, 4 và 9 nguyên tố. Nếu nó là boson, sẽ chẳng có hàng nào cả.

::: figure fig:idp-table {fig=q2-10-table width=1}
Bảng các nguyên tố ở dạng dài. Mỗi khối có bề rộng của mức tương ứng: 2 cho s, 14 cho f, 10 cho d và 6 cho p. Xét theo electron, heli thuộc khối s, nhưng nó đứng trên neon vì tính chất hoá học. Các con số là số hiệu nguyên tử ở đầu và ở cuối mỗi phần của một hàng.
:::

## Nguyên tử giữ chặt và nguyên tử cho đi

Bây giờ hãy nhìn lại hình mở đầu (@fig:idp-opening). Dọc theo một hàng, các electron vào cùng một lớp. Chúng ở những khoảng cách gần như nhau, nên chúng che chắn cho nhau kém. Qua mỗi bước, hạt nhân có thêm một proton, và phần lớn điện tích ấy được cảm thấy. Vì vậy năng lượng ion hoá tăng dọc theo hàng. Cuối hàng, lớp đã đầy. Electron tiếp theo phải bắt đầu một lớp mới, xa ở phía ngoài, và một phần lõi hoàn chỉnh che cả hạt nhân, chỉ chừa lại khoảng một điện tích. Vậy là chỉ qua một bước, năng lượng rơi xuống còn một phần ba hoặc ít hơn.

Đó là câu trả lời cho câu hỏi của chương này. Neon có điện tích 10. Với mỗi electron ngoài của nó, hai electron ở 1s che gần hết hai điện tích, và các electron còn lại che một phần chỗ còn lại. Natri có điện tích 11, nhưng electron cuối cùng của nó ngồi ở phía ngoài mười electron khác. Theo @eq:idp-zeff, nó thấy 1,84. Liti, natri, kali, rubiđi và xesi đều có một electron như thế. Chúng dễ dàng cho nó đi, và vì thế tất cả đều phản ứng với nước. Một nguyên tố đứng ngay trước một khí hiếm có một chỗ trống trong lớp, và chỗ trống ấy nằm sâu. Flo và clo lấy electron của hầu như bất cứ ai. Đặt natri và clo vào với nhau, bạn được muối ăn.

Đường đi lên không trơn. Trong hàng thứ hai có hai bậc nhỏ đi xuống.

- *Từ beri đến bo*, từ 9,32 xuống $\qty{8.30}{eV}$. Electron mới là electron đầu tiên ở 2p, và mức này nằm cao hơn 2s.
- *Từ nitơ đến oxi*, từ 14,53 xuống $\qty{13.62}{eV}$. Nitơ có ba electron ở 2p, mỗi hàm một electron, với các spin cùng hướng. Electron thứ tư phải dùng chung một hàm với một electron khác. Hai electron trong một hàm đẩy nhau mạnh hơn, nên electron thứ tư ngồi kém chắc hơn.

Bậc thứ nhất đến từ sự chắn. Bậc thứ hai đến từ dấu của trạng thái. Trong bài thực hành, bạn sẽ tìm cả hai ở những hàng khác.

## Một nguyên tử lớn bao nhiêu?

Có lẽ bạn nghĩ một nguyên tử có 50 electron phải lớn hơn hiđrô rất nhiều. Hãy nhìn @fig:idp-sizes. Mọi nguyên tử có kích thước gần như nhau, chênh nhau nhiều nhất là tám lần. Dọc theo một hàng, chúng co lại, vì hạt nhân kéo cùng một lớp mạnh hơn. Đến mỗi lớp mới, chúng lại nhảy lên. Những nguyên tử lớn nhất là các kim loại kiềm. Nguyên tử nhỏ nhất là heli, dù nó có số electron gấp đôi hiđrô.

::: figure fig:idp-sizes {fig=q2-10-sizes width=1}
Khoảng cách mà ở đó người ta tìm thấy các electron của mức ngoài cùng có electron thường xuyên nhất, tính trong trường trung bình, cho 54 nguyên tố đầu tiên. Palađi là một trường hợp đặc biệt. Nó không có electron nào ở 5s, nên mức ngoài cùng của nó là 4d.
:::

Từ liti đến rubiđi, các kim loại kiềm chỉ lớn lên từ $3{,}0\,a_0$ đến $4{,}4\,a_0$. Với hiđrô, kích thước đi theo $n^2$ (@eq:hyd-mean-r), và như thế sẽ cho thừa số sáu. Nhưng electron cuối cùng của một nguyên tử nặng cũng thấy nhiều hơn một điện tích, và điều đó kéo nó vào. Trong cùng phép tính ấy, một nguyên tử chì còn nhỏ hơn một nguyên tử natri một chút, dù nó nặng bằng chín nguyên tử natri.

::: check chk:idp-periodic-table
1. Mức nào đang được lấp trong đoạn từ gali ($Z = 31$) đến kripton ($Z = 36$)?
2. Một nguyên tố có cấu hình của xenon và một electron ở 6s. Bạn chờ đợi gì về năng lượng ion hoá, kích thước và cách nó hành xử trong nước?
3. Trong một thế giới mà spin của electron là $\frac32$, mỗi hàm của vị trí có chỗ cho bốn electron. Ba hàng đầu sẽ dài bao nhiêu? Bỏ qua mọi thay đổi khác.
:::
