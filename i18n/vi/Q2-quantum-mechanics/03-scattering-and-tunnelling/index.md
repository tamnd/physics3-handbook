---
title: Tán xạ và hiệu ứng đường hầm trong một chiều
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/index.md
source_hash: "a0774cc0"
translator: agent
reviewed_by: ""
---

::: figure fig:tnl-opening {fig=q2-03-opening width=1}
Chu kì bán rã của phân rã alpha theo năng lượng của phân rã, với 82 hạt nhân từ poloni trở đi có số proton và số neutron đều chẵn. Mỗi ô lưới theo chiều đứng là một triệu lần. Khối lượng lấy từ AME2020 [@wang2021], chu kì bán rã lấy từ NUBASE2020 [@kondev2021].
:::

Có một mẩu thori nằm trong ngăn kéo. Hạt nhân của nó phát ra hạt alpha, nhưng hiếm đến mức sau 14 tỉ năm mới hết một nửa. Một hạt nhân khác, poloni 212, cũng làm đúng việc ấy. Một mẫu poloni 212 mất đi một nửa chỉ sau $\qty{0.3}{\micro s}$.

Hai hạt alpha giống hệt nhau. Năng lượng của chúng khi rời hạt nhân chỉ khác nhau 2,2 lần. Chu kì bán rã thì khác nhau $10^{24}$ lần. @fig:tnl-opening cho thấy đó không phải là chuyện tình cờ của riêng hai hạt nhân. Trên cả dải, năng lượng nhỉnh hơn một chút thì đời sống ngắn hơn rất nhiều. Vì sao năng lượng thay đổi ít như vậy mà thời gian lại thay đổi nhiều đến thế?

Năm 1928, George Gamow tìm ra câu trả lời trong phương trình Schrödinger [@gamow1928]. Bao quanh hạt nhân là một ngọn đồi thế năng, và đỉnh đồi cao hơn năng lượng của hạt alpha nhiều. Một quả bóng có năng lượng như thế sẽ ở bên trong mãi mãi. Còn sóng thì lấn vào trong đồi một chút, và ở sườn bên kia, một phần nhỏ xíu của nó chạy ra ngoài.

Ở Chương 2, một cái đuôi như thế đã nối hai giếng với nhau. Trong chương này, ở phía bên kia không có gì giữ hạt lại. Hạt đến từ xa, gặp một chỗ thế năng thay đổi, rồi đi tiếp hoặc quay lại. Ta muốn biết mỗi điều ấy xảy ra thường xuyên đến mức nào.

Mục 1 bắt đầu với một bậc duy nhất, đi lên hoặc đi xuống. Một chùm electron tách làm đôi ở đó, ngay cả khi electron nào cũng đủ năng lượng để đi tiếp (@sec:tnl-step). Ở Mục 2, bậc cao quá. Mọi electron đều quay về, nhưng chúng đã vào bên trong (@sec:tnl-under-the-step). Mục 3 cắt cái bậc cao ấy ở phía sau, và một số electron ra được ở phía bên kia (@sec:tnl-barrier). Mục 4 xét những năng lượng mà ở đó rào cho tất cả đi qua, và những năng lượng mà ở đó hai rào liên tiếp lại chặn ít hơn một rào (@sec:tnl-resonances).

Với những điều ấy, nửa sau của chương đi ra thế giới bên ngoài. Mục 5 xét các rào có hình dạng bất kì (@sec:tnl-any-barrier). Mục 6 leo lên ngọn đồi quanh hạt nhân và trở lại với mẩu thori trong ngăn kéo (@sec:tnl-alpha). Mục 7 dùng cái đuôi của electron để nhìn thấy từng nguyên tử (@sec:tnl-microscope), còn Mục 8 đi theo một bó sóng qua rào (@sec:tnl-packets). Trong bài thực hành ở Mục 9, bạn thấy ánh sáng vượt qua một khe hở mà đáng lẽ nó không qua được (@sec:tnl-prism-lab).

## Mục tiêu

Học xong chương này, bạn có thể:

- từ các dòng xác suất, tính được một bậc trả về bao nhiêu hạt;
- nói được vì sao một hạt có thể quay lại ở chỗ thế năng của nó tụt xuống;
- dẫn ra xác suất truyền qua chính xác của rào vuông, và nói được khi nào công thức gọn $16(E/U_0)(1 - E/U_0)\,e^{-2\kappa a}$ là đủ tốt;
- tìm những năng lượng mà ở đó một rào hay một giếng cho mọi hạt đi qua;
- tính hiệu ứng đường hầm qua một rào thoải bất kì bằng một tích phân, và dùng nó giải thích các chu kì bán rã trong @fig:tnl-opening;
- ước lượng dòng điện của kính hiển vi đường hầm thay đổi thế nào theo khoảng cách;
- thấy ánh sáng chui hầm qua một khe hở mỏng hơn bước sóng.

## Kiến thức cần có

Bạn cần dòng xác suất của một chùm hạt (@sec:wfn-current) và giếng hữu hạn với các đuôi của nó (@sec:sst-finite-well). Từ M2, bạn cần sự phản xạ của sóng ở chỗ nối hai sợi dây (@sec:trw-reflection). Lớp phủ thấu kính ở E3 (@sec:ifr-films) giúp ích cho Mục 4, nhưng không có nó bạn vẫn đọc được. Về toán, bạn cần số phức, các hàm $\sinh$ và $\cosh$, và hệ hai phương trình hai ẩn.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Một electron bay chậm đến chỗ thế năng của nó đột ngột tụt xuống. Một quả bóng đến mép bàn sẽ lăn tiếp rồi rơi. Electron có luôn đi tiếp không?
2. Một chùm electron gặp một bậc thế năng cao hơn năng lượng của chúng. Tất cả đều quay về. Có khi nào có electron ở phía sau mép không?
3. Trong $10\,000$ electron, có 235 hạt qua được một cái rào. Bạn làm rào dày gấp đôi. Bây giờ có bao nhiêu hạt qua được: khoảng 118, khoảng 6, hay khoảng 1?
4. Electron có mất năng lượng khi đi qua rào không?
5. Một electron có năng lượng cao hơn đỉnh rào. Nó có luôn sang được bên kia không?
6. Một rào cho 8 trong 100 electron đi qua. Bạn đặt thêm một rào giống hệt ở phía sau. Hai rào cùng nhau có thể cho hơn 8 trong 100 hạt đi qua không?
