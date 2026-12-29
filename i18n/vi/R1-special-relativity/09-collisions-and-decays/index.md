---
title: Va chạm và phân rã
source: content/R1-special-relativity/09-collisions-and-decays/index.md
source_hash: "06e56420"
translator: agent
reviewed_by: ""
---

::: figure fig:cld-opening {fig=r1-09-opening width=1}
Khối lượng bất biến của hai muon trong mỗi sự kiện của 100 000 sự kiện mà máy dò CMS ghi được năm 2011, trong các va chạm proton ở \qty{7}{TeV} [@mccauley2017]. Mỗi khoảng rộng hơn khoảng đứng trước nó 2,3 phần trăm, và cả hai trục đều theo thang logarit. Các đỉnh nằm ở khối lượng của omega, phi, J/ψ, ψ(2S), các trạng thái Υ và Z. Các bộ kích hoạt cho hai muon đã chọn ra các sự kiện. Chúng tạo nên cái bướu rộng giữa \qty{10}{GeV} và \qty{20}{GeV}, và độ cao của các đỉnh không phải là tốc độ sinh ra các hạt.
:::

Năm 2011, Máy va chạm Hadron Lớn (LHC) ở CERN cho các proton va chạm trực diện, mỗi proton có năng lượng \qty{3.5}{TeV}. Máy dò CMS, đặt quanh một trong những điểm mà hai chùm tia cắt nhau, ghi lại vết của các hạt bay ra. Trong một số sự kiện có hai muon bay ra, một muon dương và một muon âm. Với mỗi cặp như vậy, năng lượng và động lượng của hai muon cho ta một con số, khối lượng của cặp:

$$
Mc^2 = \sqrt{(E_1 + E_2)^2 - |\mathbf{p}_1 + \mathbf{p}_2|^2 c^2} .
$$

CERN đã công bố 100 000 sự kiện như thế [@mccauley2017], và @fig:cld-opening xếp chúng theo $M$.

Giữa các đỉnh, số đếm thay đổi chậm từ khoảng này sang khoảng khác. Các cặp này không đến từ cùng một hạt, và cách chúng trải ra theo $M$ chủ yếu cho biết các bộ kích hoạt đã giữ lại những sự kiện nào. Ở một vài giá trị của $M$, số đếm vọt lên. Gần \qty{3.10}{GeV}, một khoảng chứa 5027 sự kiện, khoảng hai mươi lần số sự kiện trong các khoảng ngay dưới đỉnh, và có những đỉnh rõ gần \qty{9.46}{GeV} và \qty{91.2}{GeV}. Mỗi đỉnh là một hạt đã phân rã thành hai muon. Các hạt này sống quá ngắn để để lại vết. Hạt Z sống khoảng $2{,}6 \times 10^{-25}$ s [@navas2024]; ngay cả khi bay với tốc độ ánh sáng, nó cũng đi chưa được một phần mười bán kính của proton. Không ai nhìn thấy hạt Z. Khối lượng của nó được đọc ra từ các hạt con.

Không phải cặp muon nào cũng được giữ lại. CERN chọn những sự kiện có hai muon trái dấu với khối lượng nằm giữa \qty{0.3}{GeV} và \qty{300}{GeV}, lấy từ một dòng dữ liệu do các bộ kích hoạt cho hai muon tạo ra. Các bộ kích hoạt ưu tiên một số khối lượng hơn những khối lượng khác. Vì vậy độ cao của các đỉnh cho biết các bộ kích hoạt giữ lại những cặp như thế thường đến đâu, chứ không cho biết các va chạm sinh ra các hạt thường đến đâu.

Làm sao đọc được khối lượng của một hạt không để lại vết từ các hạt con của nó? Vì sao một hạt có khối lượng cho trước lại phân rã thành các hạt con có năng lượng xác định? Và một máy gia tốc phải truyền cho chùm tia năng lượng bao nhiêu để tạo ra một hạt có khối lượng cho trước? Chương này trả lời các câu hỏi đó bằng năng lượng và động lượng của Chương 8. Chương cũng rút ra độ dịch Compton trong vài dòng, và kết thúc bằng một bài thực hành đọc khối lượng của hạt J/ψ và hạt Z từ các sự kiện CMS.

Chương dùng chuẩn của động lượng bốn chiều (@eq:fvc-p-norm), định luật bảo toàn của nó (@der:fvc-conservation), chuẩn của một tổng (@eq:fvc-pair-norm) và hệ thức giữa năng lượng và động lượng (@eq:emc-relation).

## Mục tiêu

Sau chương này bạn có thể:

- tính khối lượng bất biến của một hệ hạt từ năng lượng và động lượng của chúng, và giải thích vì sao mọi hệ quy chiếu đều tìm được cùng một giá trị;
- chứng tỏ rằng khối lượng bất biến của một hệ ít nhất bằng tổng khối lượng các phần của nó, và tìm hệ quy chiếu trong đó hệ không có động lượng;
- tìm năng lượng và động lượng của các sản phẩm khi một hạt đứng yên phân rã hai hạt;
- chuyển một phân rã sang hệ quy chiếu trong đó hạt mẹ chuyển động, và tìm khoảng năng lượng của các sản phẩm;
- tính năng lượng ngưỡng của một phản ứng trên bia cố định và trong máy va chạm, và giải thích vì sao máy va chạm đạt tới những khối lượng lớn hơn;
- rút ra công thức Compton từ động lượng bốn chiều và áp dụng nó cho mọi bia đứng yên;
- liên hệ độ rộng của một đỉnh với thời gian sống của hạt, và phân biệt nó với độ rộng do máy dò thêm vào;
- tìm một đỉnh trong dữ liệu CMS, trừ phông dưới đỉnh, và cho biết tâm của đỉnh cùng độ bất định tính từ các số đếm.

## Bạn đã sẵn sàng chưa?

Chương này dùng động lượng bốn chiều ở Chương 7 và hệ thức giữa năng lượng và động lượng ở Chương 8. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn hãy đọc lại @sec:fvc-four-momentum, @sec:fvc-invariants và @sec:emc-relation.

::: check chk:cld-ready
1. Một proton, có năng lượng nghỉ \qty{938.272}{MeV}, có động năng \qty{2}{GeV}. Tìm năng lượng và động lượng của nó.
2. Một hạt có $E = \qty{5}{GeV}$ và $pc = \qty{3}{GeV}$. Tìm khối lượng của nó.
3. Hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$ dọc trục $x$. Trong $S$, một hạt có $E = \qty{10}{GeV}$ và $p_x c = \qty{8}{GeV}$. Tìm $E'$ và $p'_x c$, rồi kiểm tra rằng khối lượng như nhau trong cả hai hệ quy chiếu.
4. Hai photon, mỗi photon \qty{1}{MeV}, bay theo hai chiều ngược nhau. Tìm tổng năng lượng và tổng động lượng của chúng.
:::

## Dự đoán

Một proton từ máy gia tốc đập vào một proton đứng yên. Để tạo ra một phản proton, phản ứng $\mathrm{p} + \mathrm{p} \to \mathrm{p} + \mathrm{p} + \mathrm{p} + \bar{\mathrm{p}}$ phải tạo ra năng lượng nghỉ của hai proton, \qty{1.877}{GeV}. Trước khi đọc tiếp, hãy đoán xem proton chuyển động cần động năng bao nhiêu: \qty{1.877}{GeV}, gấp đôi con số đó, hay hơn nữa? Hãy ghi lại dự đoán kèm một lí do. @sec:cld-thresholds trả lời câu hỏi này.
