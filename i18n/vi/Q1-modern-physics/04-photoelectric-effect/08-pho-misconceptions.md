---
title: Các quan niệm sai
source: content/Q1-modern-physics/04-photoelectric-effect/08-pho-misconceptions.md
source_hash: "da0cd370"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về hiện tượng quang điện và photon là phổ biến, trong sách cũng như trên lớp. Mỗi ý tưởng dưới đây đi kèm các bằng chứng chống lại nó.

::: misconception mis:pho-brighter-faster (Ánh sáng mạnh hơn cho electron nhanh hơn)
Công suất của ánh sáng quyết định số electron, không phải năng lượng của chúng. Trong @fig:pho-iv-intensity dòng bão hoà tăng gấp đôi khi công suất tăng gấp đôi, nhưng cả hai đường cong kết thúc tại cùng một hiệu điện thế hãm (@sec:pho-observations). Một chùm sáng mạnh hơn có nhiều photon hơn mỗi giây, và mỗi photon vẫn có $h\nu$. Chỉ tần số thay đổi năng lượng lớn nhất: trong ống của Millikan, số đọc hãm dịch đi $\qty{2.62}{V}$ từ vạch 5461 đến vạch 2535 (@xp:pho-millikan). Một sóng sẽ cho điều ngược lại, một năng lượng lớn nhất tăng theo cường độ và không phụ thuộc vào tần số (@fig:pho-wave-vs-data).
:::

::: misconception mis:pho-wait-long-enough (Mọi ánh sáng đều giải phóng electron nếu nó đủ mạnh hoặc chiếu đủ lâu)
Dưới tần số ngưỡng không có electron nào rời đi, với bất kì cường độ nào và sau bất kì thời gian nào. Natri của Millikan có ngưỡng gần $\qty{684}{nm}$ (@sec:pho-millikan): vạch đỏ của nó tại $\qty{623.5}{nm}$ cho một dòng điện, và ánh sáng có bước sóng dài hơn ngưỡng không cho dòng điện nào. Đồng, với công thoát khoảng $\qty{4.65}{eV}$, không cho dòng điện trong bất kì ánh sáng nhìn thấy nào. Một photon có quá ít năng lượng không thể giải phóng một electron, và hai photon không cộng năng lượng của chúng trong ánh sáng của một bóng đèn, vì xác suất để một electron nhận hai photon quá nhỏ. Quy tắc này chỉ sai trong các xung ngắn và mạnh của một laser, nơi một electron có thể nhận hai photon (@exr:pho-two-photon). Ngay cả ở đó năng lượng vẫn đến theo từng photon nguyên vẹn, và năng lượng lớn nhất là $2h\nu - \phi$.
:::

::: misconception mis:pho-photon-shares (Một photon trao một phần năng lượng của nó cho electron và đi tiếp với phần còn lại)
Trong hiện tượng quang điện, photon bị hấp thụ: nó trao toàn bộ năng lượng $h\nu$ của nó cho một electron và biến mất (@law:pho-einstein, @sec:pho-einstein-equation). Các electron rời đi với năng lượng nhỏ hơn $K_\mathrm{max}$ đã mất năng lượng bên trong kim loại, trên đường tới bề mặt, chứ không phải nhận ít hơn từ photon. Một photon trao một phần năng lượng của nó và đi tiếp với bước sóng dài hơn thì có tồn tại, nhưng đó là một quá trình khác, sự tán xạ một photon bởi một electron, mà Chương 5 mô tả. Một electron tự do không thể hấp thụ trọn một photon: năng lượng và động lượng không thể cùng được bảo toàn. Trong hiện tượng quang điện, kim loại quanh electron nhận động lượng của photon.
:::

::: misconception mis:pho-stop-work-function (Hiệu điện thế hãm cho công thoát của cực phát)
Điện thế mà một nguồn đặt giữa cực phát và cực thu không phải là điện thế mà các electron cảm nhận. Hai kim loại có công thoát khác nhau, và hiệu điện thế tiếp xúc $V_\mathrm{c}$ cộng thêm vào điện thế của nguồn (@eq:pho-contact, @sec:pho-millikan). Theo @eq:pho-millikan-line, điểm dòng điện ngừng cho $h\nu - \phi_\mathrm{C}$, với công thoát của cực thu. Trong ống của Millikan, đường thẳng của các số đọc hãm cắt không tại $1{,}040 \times 10^{15}\ \mathrm{Hz}$, ngưỡng của lưới đồng. Ngưỡng của natri ở tại $4{,}38 \times 10^{14}\ \mathrm{Hz}$, và ông chỉ tìm ra nó nhờ hiệu điện thế tiếp xúc $\qty{2.51}{V}$, mà ông đo riêng. Hệ số góc $h/e$ không bị ảnh hưởng, vì hiệu điện thế tiếp xúc dịch mọi điểm đi cùng một lượng.
:::

::: misconception mis:pho-nobel-relativity (Einstein nhận Giải Nobel vì thuyết tương đối)
Einstein nhận Giải Nobel vật lí năm 1921 "vì những đóng góp cho Vật lí lí thuyết, và đặc biệt vì sự khám phá ra định luật của hiện tượng quang điện". Thuyết tương đối không được nhắc tới. Định luật của giải thưởng là @law:pho-einstein, mà các phép đo năm 1916 của Millikan đã xác nhận (@xp:pho-millikan, @sec:pho-millikan). Uỷ ban cũng không trao giải cho chính lượng tử ánh sáng: năm 1921 phần lớn các nhà vật lí vẫn chưa chấp nhận nó, và sự tán xạ tia X của Chương 5 đến hai năm sau đó.
:::

::: misconception mis:pho-led-exact (Điện áp mở của một đèn LED bằng năng lượng của các photon của nó chia cho $e$)
@eq:pho-led là một mô hình, không phải một định luật. Dòng điện của một đèn LED tăng liên tục theo hiệu điện thế, nên điện áp mở phụ thuộc vào dòng điện được chọn. Năng lượng của các electron và lỗ trống gặp nhau phụ thuộc vào vật liệu và vào nhiệt của tinh thể. Trong bản ghi mẫu của @lab:pho-led-planck, $eV_\mathrm{on}$ tại $\qty{1}{mA}$ sai khác $h\nu$ từ $\qty{-0.18}{eV}$ đến $\qty{+0.04}{eV}$, và hệ số góc lớn hơn 13 phần trăm. Thí nghiệm cho thấy năng lượng của một photon tăng theo tần số của nó, với một hệ số góc gần $h/e$, nhưng nó chỉ đo $h$ tới khoảng 15 phần trăm. Ống của Millikan, trong đó mỗi electron nhận một photon và điểm dòng điện ngừng là sắc nét, đã đo nó tới khoảng 1 phần trăm.
:::
