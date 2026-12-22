---
title: Tóm tắt
source: content/M1-mechanics/03-newtons-laws/summary.md
source_hash: "d170b875"
translator: agent:m1ch03
reviewed_by: ""
---

Một vật giữ nguyên vận tốc nếu không có lực tác dụng lên nó. Tính chất này là quán tính, và định luật 1 diễn đạt nó như sau: trong một hệ quy chiếu quán tính, một vật chịu hợp lực bằng không thì chuyển động với vận tốc không đổi. Hệ quy chiếu quán tính là hệ mà trong đó điều này đúng. Nếu coi mặt đất là hệ quán tính thì sai số khoảng 3 phần nghìn của $g$, nên ta dùng nó như một hệ quán tính trong các Chương 3 đến 12.

Lực là tác dụng đẩy hay kéo của một vật khác. Ta đo lực bằng một lò xo đã chuẩn hóa, và các lực cộng với nhau như các vectơ. Khối lượng của vật là số đo quán tính của nó; ta so sánh nó với một khối lượng chuẩn qua tỉ số các gia tốc do cùng một lực gây ra. Từ năm 2019, kilôgam dựa trên một giá trị cố định của hằng số Planck, và một cân Kibble biến giá trị đó thành một khối lượng.

Định luật 2, $\mathbf{F}_\text{net} = m\mathbf{a}$, cho biết lực làm thay đổi vận tốc như thế nào. Đó là một phương trình vi phân của vị trí, và vị trí cùng vận tốc tại một thời điểm xác định toàn bộ chuyển động. Định luật không còn đúng ở tốc độ gần tốc độ ánh sáng và ở bên trong nguyên tử.

Định luật 3 nói rằng các lực xuất hiện thành từng cặp lực tương tác. Nếu vật A tác dụng một lực lên vật B, thì B tác dụng lên A một lực có cùng độ lớn và ngược hướng, cùng loại và cùng lúc. Hai lực này tác dụng lên hai vật khác nhau, nên chúng không bao giờ triệt tiêu nhau trong hợp lực tác dụng lên một vật. Mỗi lực trong một giản đồ lực có lực cùng cặp đặt lên một vật khác.

Giản đồ lực vẽ riêng một vật, với một mũi tên cho mỗi lực mà vật khác tác dụng lên nó. Với các vật nối với nhau, ta vẽ một giản đồ cho mỗi vật, viết định luật 2 cho từng thành phần, và thêm các liên kết của dây và của bề mặt. Với cả một hệ vật, các nội lực triệt tiêu nhau theo từng cặp, và chỉ các ngoại lực làm thay đổi chuyển động của hệ.

Phương trình chuyển động $m\ddot{x} = F(t, x, v)$ giải được bằng tay khi lực chỉ phụ thuộc thời gian, chỉ phụ thuộc vận tốc, hoặc chỉ phụ thuộc vị trí. Một lực đẩy không đổi cùng một lực cản tuyến tính cho $v = v_t(1 - e^{-t/\tau})$, và mô hình này khớp với thời gian từng chặng của một cuộc chạy \qty{100}{m} trong phạm vi khoảng \qty{0.02}{s}, bằng độ bất định của các thời gian. Với phần lớn các lực khác, máy tính đi từng bước nhỏ theo thời gian. Sai số của phương pháp Euler giảm theo bước $\Delta t$, và sai số của phương pháp điểm giữa giảm theo $(\Delta t)^2$.

@fig:summary-three-laws đặt các định luật cạnh nhau.

::: figure fig:summary-three-laws {fig=m1-03-summary-three-laws width=1 alt="Ba hình. Thứ nhất: một đĩa trượt không chịu lực nào chuyển động trên một đường thẳng với các chấm cách đều nhau. Thứ hai: một xe với một mũi tên hợp lực và một mũi tên gia tốc cùng hướng. Thứ ba: hai xe đẩy nhau, với các mũi tên bằng nhau và ngược chiều."}
Ba định luật trong một hình. (a) Định luật 1: khi hợp lực bằng không, vận tốc không đổi. (b) Định luật 2: gia tốc có hướng của hợp lực, và có độ lớn $F_\text{net}/m$. (c) Định luật 3: hai vật đẩy nhau bằng các lực có cùng độ lớn và ngược hướng, mỗi lực tác dụng lên một vật.
:::

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $\mathbf{F}$ | một lực | N | @sec:force-and-mass |
| $\mathbf{F}_\text{net}$ | hợp lực, tổng vectơ của mọi lực tác dụng lên một vật | N | @sec:force-and-mass |
| $m$ | khối lượng, số đo quán tính | kg | @sec:force-and-mass |
| $\mathbf{F}_g = m\mathbf{g}$ | trọng lượng, lực hút của Trái Đất | N | @sec:second-law |
| $\mathbf{F}_N$ | phản lực pháp tuyến của một bề mặt | N | @sec:second-law |
| $\mathbf{F}_f$ | lực ma sát của một bề mặt | N | @sec:second-law |
| $\mathbf{a}$ | gia tốc | m/s² | @sec:second-law |
| N | niutơn, \qty{1}{kg m/s^2} | | @sec:second-law |
| $\mathbf{F}_{\text{A lên B}}$ | lực của vật A tác dụng lên vật B | N | @sec:third-law |
| $F_T$ | lực căng của một sợi dây | N | @sec:free-body-diagrams |
| $\tau$ | hằng số thời gian của lực cản tuyến tính, $m/b$ | s | @sec:equations-of-motion |
| $v_t$ | tốc độ giới hạn, $F_0\tau/m$ | m/s | @sec:equations-of-motion |
| $\Delta t$ | bước thời gian của một phương pháp số | s | @sec:equations-of-motion |
